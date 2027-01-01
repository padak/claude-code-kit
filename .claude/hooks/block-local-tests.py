#!/usr/bin/env python3
"""PreToolUse hook: refuse to run test suites on this Mac.

Local test runs overload the laptop, and a written rule alone did not stop them.
Commands sent to another machine (ssh, the remote-test script) pass through.
It catches accidents, not deliberate evasion: a script that runs tests inside
itself is not inspected. On any parsing problem the command is allowed.

Override, only after the user said yes in chat: prefix the command with
LOCAL_TESTS_APPROVED=1.
"""

import json
import re
import shlex
import sys
from pathlib import PurePath

RUNNERS = {
    "pytest", "py.test", "tox", "nox", "vitest", "jest", "mocha",
    "rspec", "phpunit", "ctest",
}
# program -> subcommands that run tests
SUBCOMMANDS = {
    "cargo": {"test", "t", "nextest"},
    "go": {"test"},
    "swift": {"test"},
    "deno": {"test"},
    "dotnet": {"test"},
    "playwright": {"test"},
    "xcodebuild": {"test", "test-without-building"},
    "mvn": {"test", "verify"},
    "gradle": {"test", "check"},
    "gradlew": {"test", "check"},
    "mvnw": {"test", "verify"},
    "manage.py": {"test"},
}
PREFIXES = {"env", "time", "nice", "nohup", "timeout", "gtimeout", "exec",
            "command", "caffeinate", "sudo", "xargs", "npx", "bunx"}
PACKAGE_MANAGERS = {"npm", "pnpm", "yarn", "bun"}
SHELLS = {"bash", "sh", "zsh"}
# options followed by a separate value
VALUED = {"--dir", "-C", "--filter", "-F", "--prefix", "--with", "--with-requirements", "--python", "-p",
          "--project", "--directory", "--extra", "--group", "--env-file",
          "--package", "-n", "-u", "-f", "-P", "--cwd", "--workspace"}
TEST_NAME = re.compile(r"(^|[-_:.])(tests?|e2e)([-_:.]|$)")
TEST_TARGETS = {"check", "verify", "ci", "cli-spec-check", "unit", "integration"}
# options that only list or compile
HARMLESS = {"--version", "--help", "--fixtures", "--markers", "--no-run"}
ASSIGNMENT = re.compile(r"^[A-Za-z_]\w*=")
HEREDOC = re.compile(r"<<-?\s*(['\"]?)(\w+)\1([^\n]*)\n.*?\n\s*\2(?=\n|$)", re.S)


def positional(args):
    """Drop options and their values."""
    out, skip = [], False
    for arg in args:
        if skip:
            skip = False
        elif arg.startswith("-"):
            skip = arg in VALUED
        else:
            out.append(arg)
    return out


def drop_options(args):
    """Drop leading options only, keeping the inner command intact."""
    i = 0
    while i < len(args) and args[i].startswith("-"):
        i += 2 if args[i] in VALUED else 1
    return args[i:]


def names_tests(name):
    return name in TEST_TARGETS or bool(TEST_NAME.search(name))


def runs_tests(words):
    while words and ASSIGNMENT.match(words[0]):
        if words[0] == "LOCAL_TESTS_APPROVED=1":
            return False
        words = words[1:]
    if not words:
        return False
    program, args = PurePath(words[0]).name, words[1:]

    if program == "command" and args[:1] in (["-v"], ["-V"]):
        return False
    if program == "sudo":
        args = [a for a in args if a != "-n"]
    if program in PREFIXES:
        rest = drop_options(args)
        if program in {"timeout", "gtimeout"}:
            rest = rest[1:]
        return runs_tests(rest)
    if program in {"uv", "poetry", "pipenv", "hatch"}:
        rest = drop_options(args)
        return bool(rest) and rest[0] == "run" and runs_tests(drop_options(rest[1:]))
    if program == "bundle":
        return args[:1] == ["exec"] and runs_tests(args[1:])
    if program == "uvx":
        return runs_tests(drop_options(args))
    if program in SHELLS:
        for i, arg in enumerate(args[:-1]):
            if re.fullmatch(r"-[a-z]*c", arg):
                return command_runs_tests(args[i + 1])
        return False
    if re.fullmatch(r"python[\d.]*", program):
        if "-m" in args:
            module = args[args.index("-m") + 1:]
            return bool(module) and (module[0] == "unittest" or runs_tests(module))
        rest = drop_options(args)
        return bool(rest) and PurePath(rest[0]).name == "manage.py" and runs_tests(rest)
    if program == "node":
        return "--test" in args
    if program in RUNNERS:
        listing = program in {"tox", "nox"} and "-l" in args
        return not listing and not HARMLESS & set(args)
    if program in SUBCOMMANDS:
        if HARMLESS & set(args):
            return False
        found = [a for a in positional(args) if not a.startswith("+")]
        if program in {"xcodebuild", "mvn", "mvnw", "gradle", "gradlew"}:
            return bool(SUBCOMMANDS[program] & set(found))
        return bool(found) and found[0] in SUBCOMMANDS[program]
    if program in {"make", "gmake"}:
        dry_run = {"-n", "--dry-run", "--just-print"} & set(args)
        return not dry_run and any(names_tests(t) for t in positional(args) if "=" not in t)
    if program in PACKAGE_MANAGERS:
        rest = drop_options(args)
        if not rest:
            return False
        if rest[0] in {"exec", "dlx", "x"}:
            return runs_tests(drop_options([a for a in rest[1:] if a != "--"]))
        if rest[0] in {"run", "run-script"}:
            rest = drop_options(rest[1:])
            return bool(rest) and names_tests(rest[0])
        return rest[0] in {"t", "test", "check", "verify"} or (
            program != "npm" and (runs_tests(rest) or rest[0].startswith(("test:", "e2e"))))
    if program in {"docker", "podman", "docker-compose"}:
        for i, arg in enumerate(args):
            if arg in {"run", "exec"}:
                # the image or service name and its options precede the inner command
                return any(runs_tests(args[j:]) for j in range(i + 1, len(args)))
        return False
    return False


def tokenize(command):
    lexer = shlex.shlex(command.replace("\n", " ; "), posix=True, punctuation_chars=True)
    lexer.whitespace_split = True
    lexer.commenters = ""
    return list(lexer)


def command_runs_tests(command):
    command = HEREDOC.sub(r"\3\n", command).replace("\\\n", " ")
    command = re.sub(r"(?m)^\s*#.*$", "", command)
    try:
        tokens = tokenize(command)
    except ValueError:  # often an apostrophe in a trailing comment
        tokens = tokenize(re.sub(r"(?m)\s#.*$", "", command))
    words = []
    for token in [*tokens, ";"]:
        if token and set(token) <= set("();<>|&"):
            if runs_tests(words):
                return True
            words = []
        elif token not in {"if", "then", "else", "do", "while", "!", "{", "}"}:
            words.append(token)
    return False


def main():
    if sys.platform != "darwin":
        return 0
    try:
        command = json.load(sys.stdin).get("tool_input", {}).get("command") or ""
        blocked = command_runs_tests(command)
    except (ValueError, AttributeError, TypeError, IndexError, RecursionError):
        return 0
    if not blocked:
        return 0
    print(
        "Blocked: tests do not run on this Mac, not even a single file. Push the branch "
        "and use the remote-test skill, or let CI run them. If the repo has neither, ask "
        "the user; only after an explicit yes in chat, prefix the command with "
        "LOCAL_TESTS_APPROVED=1.",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())
