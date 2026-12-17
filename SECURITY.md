# Security Policy

## Supported Versions

We provide security updates for the following versions:

| Version | Supported |
|---------|-----------|
| 1.x.x   | ✅ Yes    |
| < 1.0   | ❌ No     |

## Reporting a Vulnerability

**Please do not report security vulnerabilities through public GitHub issues.**

Instead, please report them via one of these channels:

### Preferred: GitHub Security Advisories

1. Go to the [Security tab](https://github.com/chaitanya3306/first-one-demo/security) of this repository
2. Click "Report a vulnerability"
3. Fill in the details and submit

### Alternative: Email

Send details to: **security@chaitanya3306.github.io** (replace with actual email)

### What to Include

Please provide as much information as possible:

- **Description** of the vulnerability
- **Steps to reproduce** the issue
- **Impact** assessment (what could an attacker achieve?)
- **Affected versions** (if known)
- **Suggested fix** (if you have one)
- **Your contact information** for follow-up

## Response Timeline

| Stage | Timeline |
|-------|----------|
| Initial acknowledgment | Within 48 hours |
| Triage & assessment | Within 1 week |
| Fix development | Within 30 days (varies by severity) |
| Public disclosure | After fix is released |

## Severity Classification

We use CVSS 3.1 for severity rating:

| Rating | CVSS Score | Response |
|--------|------------|----------|
| Critical | 9.0–10.0 | Immediate priority |
| High | 7.0–8.9 | High priority |
| Medium | 4.0–6.9 | Normal priority |
| Low | 0.1–3.9 | Low priority |

## Disclosure Policy

- We follow **coordinated disclosure**
- Vulnerabilities are disclosed **after a fix is available**
- Credit is given to reporters (unless anonymity requested)
- CVE identifiers requested for significant vulnerabilities

## Security Best Practices

### For Users

- Keep dependencies updated (Dependabot alerts enabled)
- Use the latest supported version
- Review release notes for security fixes
- Report suspicious activity

### For Contributors

- Never commit secrets, keys, or credentials
- Use `.env` files (gitignored) for local config
- Run security scans before PR: `trivy fs .`
- Follow secure coding practices

## Security Tooling

This repository uses:

- **CodeQL** — Static analysis for security vulnerabilities
- **Dependabot** — Automated dependency updates
- **Trivy** — Vulnerability scanning in CI
- **Dependency Review** — PR dependency analysis
- **Secret Scanning** — GitHub's built-in secret detection

## Acknowledgments

We appreciate responsible disclosure and will acknowledge contributors in our [Security Hall of Fame](https://github.com/chaitanya3306/first-one-demo/security/advisories) (unless anonymity requested).

---

**Thank you for helping keep this project secure!** 🔒