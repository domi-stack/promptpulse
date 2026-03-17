# Contributing to promptpulse

Thanks for taking the time to contribute! 🎉

## How to contribute

1. Fork the repo
2. Create a feature branch: `git checkout -b feature/my-feature`
3. Make your changes and add tests
4. Run the test suite: `pytest tests/`
5. Commit with a clear message: `git commit -m "feat: add X analyzer"`
6. Open a Pull Request

## Development setup

```bash
git clone https://github.com/domi-stack/promptpulse
cd promptpulse
pip install -e ".[dev]"
```

## Code style

- We use `black` for formatting and `ruff` for linting
- Run `make lint` before submitting a PR
- Add tests for any new analyzer or feature

## Commit conventions

We follow [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` new feature
- `fix:` bug fix
- `docs:` documentation only
- `test:` adding or updating tests
- `refactor:` code change that neither fixes a bug nor adds a feature

## Reporting bugs

Open an issue with:
- Your OS and Python version
- The prompt you were analyzing
- The full error output

## Suggesting features

Open a discussion before opening a PR for large features — let's align first.
