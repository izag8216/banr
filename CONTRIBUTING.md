# Contributing to banr

## Development Setup

```bash
git clone https://github.com/izag8216/banr.git
cd banr
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

## Running Tests

```bash
pytest
```

## Code Style

- Python 3.10+
- Type annotations on all function signatures
- Line length: 100 characters max
- Use `ruff` for linting

## Pull Request Process

1. Fork the repository
2. Create a feature branch (`git checkout -b feat/my-feature`)
3. Write tests for your changes
4. Ensure all tests pass (`pytest`)
5. Commit with conventional commit messages (`feat:`, `fix:`, `docs:`, etc.)
6. Open a pull request

## Adding New Fonts

1. Add font definition to `src/banr/fonts.py`
2. Ensure consistent row height and row width for all characters
3. Cover A-Z, 0-9, space, and basic punctuation
4. Add tests in `tests/test_fonts.py`

## Adding New Output Formats

1. Add formatter function to `src/banr/formatters.py`
2. Register in `FORMATTERS` dict
3. Add tests in `tests/test_formatters.py`

## Commit Convention

```
<type>: <description>

Types: feat, fix, refactor, docs, test, chore, perf, ci
```
