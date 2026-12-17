# First One Demo

[![CI](https://github.com/chaitanya3306/first-one-demo/actions/workflows/ci.yml/badge.svg)](https://github.com/chaitanya3306/first-one-demo/actions/workflows/ci.yml)
[![CodeQL](https://github.com/chaitanya3306/first-one-demo/actions/workflows/codeql.yml/badge.svg)](https://github.com/chaitanya3306/first-one-demo/actions/workflows/codeql.yml)
[![Dependabot](https://img.shields.io/badge/Dependabot-enabled-brightgreen)](https://github.com/chaitanya3306/first-one-demo/security/dependabot)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)

> A demonstration repository showcasing best practices for GitHub repository setup, CI/CD, security, and documentation.

## 🚀 Features

- **Continuous Integration** — Automated linting, formatting, and testing on every push/PR
- **Security Scanning** — CodeQL analysis and Trivy vulnerability scanning
- **Dependency Management** — Automated Dependabot updates with review
- **Code Quality** — Ruff, Black, isort for Python; ESLint/Prettier for JS
- **Documentation** — Comprehensive guides for contributors

## 📦 Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+ (optional, for JS tooling)

### Installation

```bash
# Clone the repository
git clone https://github.com/chaitanya3306/first-one-demo.git
cd first-one-demo

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

## 🛠 Development

### Code Style

This project uses:
- **Ruff** — Fast Python linter
- **Black** — Python code formatter
- **isort** — Import sorter

```bash
# Run all checks
ruff check .
black --check .
isort --check-only .

# Auto-fix issues
ruff check --fix .
black .
isort .
```

### Running Tests

```bash
# Run tests with coverage
pytest --cov=. --cov-report=term-missing

# Run specific test file
pytest tests/test_example.py -v
```

### Pre-commit Hooks

```bash
# Install pre-commit
pip install pre-commit
pre-commit install

# Run manually
pre-commit run --all-files
```

## 📁 Project Structure

```
first-one-demo/
├── .github/
│   ├── workflows/          # GitHub Actions workflows
│   ├── ISSUE_TEMPLATE/     # Issue templates
│   ├── PULL_REQUEST_TEMPLATE/  # PR template
│   ├── dependabot.yml      # Dependabot configuration
│   └── dependency-review-config.yml
├── src/                    # Source code
├── tests/                  # Test files
├── docs/                   # Documentation
├── requirements.txt        # Production dependencies
├── requirements-dev.txt    # Development dependencies
├── pyproject.toml          # Project configuration
├── .pre-commit-config.yaml # Pre-commit hooks
└── README.md
```

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📋 Issue Templates

- [Bug Report](.github/ISSUE_TEMPLATE/bug_report.yml)
- [Feature Request](.github/ISSUE_TEMPLATE/feature_request.yml)
- [Documentation](.github/ISSUE_TEMPLATE/documentation.yml)

## 🔒 Security

See [SECURITY.md](SECURITY.md) for our security policy and how to report vulnerabilities.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [GitHub Actions](https://github.com/features/actions) for CI/CD
- [CodeQL](https://codeql.github.com/) for security analysis
- [Dependabot](https://dependabot.com/) for dependency updates
- [Ruff](https://github.com/astral-sh/ruff) for fast Python linting
- [Black](https://black.readthedocs.io/) for code formatting

---

**Made with ❤️ by [Chaitanya Shimpi](https://github.com/chaitanya3306)**