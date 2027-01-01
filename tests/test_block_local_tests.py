"""Commands the block-local-tests hook must block or let through."""

import importlib.util
import pathlib
import unittest

HOOK = pathlib.Path(__file__).parents[1] / ".claude/hooks/block-local-tests.py"
spec = importlib.util.spec_from_file_location("block_local_tests", HOOK)
hook = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hook)

BLOCKED = [
    'pytest',
    'pytest tests/test_a.py::x -q',
    'pytest -l',
    'cd api && uv run pytest tests/ -n auto',
    'uv run --extra dev --with foo pytest -q',
    '.venv/bin/python -m pytest x.py',
    'PYTHONPATH=.:tests python3 -m unittest tests.foo',
    'make test',
    'make -s test',
    'make -C api api-test',
    'make check',
    'make cli-spec-check',
    'npm test',
    'npm run test:unit',
    'pnpm --dir web check',
    'pnpm --dir web exec vitest run a.test.ts',
    'pnpm vitest run',
    'npx playwright test',
    'yarn jest',
    'cargo test -p ironcalc_base',
    'cargo +nightly test',
    'go test ./...',
    "xcodebuild -scheme App -destination 'name=iPhone 17' test",
    'swift test',
    'bash -lc "cd x && pytest -q"',
    'timeout 60 pytest -q',
    'echo hi; (pytest) | tail -5',
    'FOO=1 pytest',
    'docker compose exec api pytest',
    'node --test',
    'git status\npytest -q',
    "# don't worry\npytest -q",
    'python manage.py test app',
    './mvnw test',
    'bundle exec rspec',
    'npm run integration',
    'docker compose run --rm app npm test',
    'docker run --rm -v a:b img pytest -q',
    'uv run --with-requirements r.txt pytest',
    'ls | xargs -P 4 pytest',
    'sudo -n pytest',
    "pytest # don't forget",
    "echo ' LOCAL_TESTS_APPROVED=1 x' && pytest",
]

ALLOWED = [
    'ssh rtx "cd x && pytest -q"',
    'bash ~/.claude/skills/remote-test/scripts/run.sh main tests/a.py',
    'git commit -m "pytest: fix\nmake test passes"',
    'grep -rn pytest .',
    "cat > a.md <<'EOF'\npytest -q\nmake test\nEOF\nls",
    'make build',
    'make loc-check',
    'make skill-check',
    'make version-gate-check',
    'make check-versions',
    'uv run ruff check .',
    'pnpm --dir web lint',
    'npm run typecheck',
    'pnpm precheck:check',
    'gh pr checks 12',
    'test -f x && ls',
    '[ -f x ] && echo test',
    'cargo build',
    'go build ./...',
    'LOCAL_TESTS_APPROVED=1 pytest a.py',
    'uv add --dev pytest',
    'pip show pytest',
    'pytest --version',
    'codex exec -m x "do not run pytest" < /dev/null',
    'git checkout test',
    'python3 script.py',
    'docker build -t test .',
    '',
    'command -v pytest',
    'pytest --fixtures',
    'tox -l',
    'make -n test',
    'cargo test --no-run',
    'docker logs pytest',
    'docker pull reg/pytest',
    'docker compose up -d',
    'docker run --rm postgres:16',
    'cd x && LOCAL_TESTS_APPROVED=1 uv run pytest a.py',
    'python manage.py migrate',
]


class BlockLocalTests(unittest.TestCase):
    def test_blocked(self):
        for command in BLOCKED:
            with self.subTest(command=command):
                self.assertTrue(hook.command_runs_tests(command))

    def test_allowed(self):
        for command in ALLOWED:
            with self.subTest(command=command):
                self.assertFalse(hook.command_runs_tests(command))


if __name__ == "__main__":
    unittest.main()
