# Contributing Guide

Thank you for your interest in contributing to **First One Demo**! 🎉

This document provides guidelines for contributing to this project. Please read it carefully before making any contributions.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Workflow](#development-workflow)
- [Code Style](#code-style)
- [Testing](#testing)
- [Commit Messages](#commit-messages)
- [Pull Request Process](#pull-request-process)
- [Review Process](#review-process)

## Code of Conduct

This project follows the [Contributor Covenant Code of Conduct](CODE_OF_CONDUCT.md). By participating, you are expected to uphold this code.

## Getting Started

### Prerequisites

- Python 3.11+
- Git
- A GitHub account

### Setting Up Your Development Environment

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/YOUR_USERNAME/first-one-demo.git
   cd first-one-demo
   ```
3. **Add upstream remote**:
   ```bash
   git remote add upstream https://github.com/chaitanya3306/first-one-demo.git
   ```
4. **Create a virtual environment**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   ```
5. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   pip install -r requirements-dev.txt
   ```
6. **Install pre-commit hooks**:
   ```bash
   pre-commit install
   ```

## Development Workflow

### 1. Create a Branch

```bash
# Sync with upstream
git fetch upstream
git checkout main
git merge upstream/main

# Create feature branch
git checkout -b feature/your-feature-name
```

**Branch naming conventions:**
- `feature/description` — New features
- `fix/description` — Bug fixes
- `docs/description` — Documentation updates
- `refactor/description` — Code refactoring
- `chore/description` — Maintenance tasks

### 2. Make Changes

- Write clean, readable code
- Follow the project's code style
- Add tests for new functionality
- Update documentation as needed

### 3. Run Quality Checks

Before committing, run all quality checks:

```bash
# Linting
ruff check .

# Formatting
black --check .
isort --check-only .

# Tests
pytest --cov=. --cov-report=term-missing

# Pre-commit (runs all checks)
pre-commit run --all-files
```

### 4. Commit Changes

Follow the [commit message convention](#commit-messages):

```bash
git add .
git commit -m "feat: add amazing new feature"
```

### 5. Push and Create PR

```bash
git push origin feature/your-feature-name
```

Then open a Pull Request on GitHub using the PR template.

## Code Style

### Python

- **Formatter**: [Black](https://black.readthedocs.io/) (line length: 88)
- **Linter**: [Ruff](https://github.com/astral-sh/ruff)
- **Import sorting**: [isort](https://pycqa.github.io/isort/) (Black compatible)
- **Type hints**: Encouraged for public APIs

Configuration in `pyproject.toml`.

### JavaScript/TypeScript (if applicable)

- **Formatter**: [Prettier](https://prettier.io/)
- **Linter**: [ESLint](https://eslint.org/)

### General Principles

- Write self-documenting code
- Use meaningful variable/function names
- Keep functions small and focused
- Add docstrings for public functions/classes
- Comment *why*, not *what*

## Testing

### Running Tests

```bash
# All tests with coverage
pytest --cov=. --cov-report=term-missing

# Specific test file
pytest tests/test_module.py -v

# With verbose output
pytest -v

# Stop on first failure
pytest -x
```

### Writing Tests

- Place tests in `tests/` directory
- Name test files: `test_<module>.py`
- Name test functions: `test_<what_is_tested>`
- Use `pytest` fixtures for setup/teardown
- Aim for >80% coverage

### Test Categories

- **Unit tests** — Test individual functions/classes in isolation
- **Integration tests** — Test component interactions
- **End-to-end tests** — Test full workflows

## Commit Messages

We follow [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

### Types

| Type | Description |
|------|-------------|
| `feat` | New feature |
| `fix` | Bug fix |
| `docs` | Documentation only |
| `style` | Formatting, missing semicolons, etc. |
| `refactor` | Code change that neither fixes a bug nor adds a feature |
| `perf` | Performance improvement |
| `test` | Adding missing tests or correcting existing tests |
| `chore` | Maintenance, dependencies, build, CI |
| `ci` | CI/CD changes |

### Examples

```bash
feat: add user authentication module
fix: handle null pointer in data parser
docs: update API documentation for v2
refactor: simplify validation logic in user service
test: add unit tests for payment processor
chore: update dependencies to latest versions
```

### Scope (optional)

```
feat(auth): add OAuth2 support
fix(api): handle rate limiting in requests
```

## Pull Request Process

### Before Submitting

- [ ] All quality checks pass locally
- [ ] Tests pass (including new tests)
- [ ] Documentation updated
- [ ] CHANGELOG.md updated (if applicable)
- [ ] Branch is up to date with `main`

### PR Requirements

1. **Title**: Follow conventional commits format
2. **Description**: Use the PR template
3. **Linked Issues**: Reference related issues
4. **Review**: At least 1 approval required
5. **CI**: All checks must pass

### PR Checklist

- [ ] Descriptive title and description
- [ ] Related issues linked
- [ ] Tests added/updated
- [ ] Documentation updated
- [ ] No merge conflicts
- [ ] CI passing

## Review Process

### For Contributors

- Respond to review comments promptly
- Make requested changes in new commits (don't force push unless asked)
- Ask for clarification if needed

### For Reviewers

- Be constructive and respectful
- Focus on code correctness, style, and maintainability
- Approve when confident; request changes when needed
- Check that tests pass and coverage is adequate

## Getting Help

- **Questions**: Open a [Discussion](https://github.com/chaitanya3306/first-one-demo/discussions)
- **Bugs**: File a [Bug Report](https://github.com/chaitanya3306/first-one-demo/issues/new?template=bug_report.yml)
- **Features**: Submit a [Feature Request](https://github.com/chaitanya3306/first-one-demo/issues/new?template=feature_request.yml)

## Recognition

Contributors will be recognized in:
- `CONTRIBUTORS.md` (auto-generated)
- Release notes
- GitHub's contributor graph

---

**Thank you for contributing!** 🙏