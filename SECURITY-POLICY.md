# Security Policy and Best Practices

## Overview

This document outlines the security policies and best practices for the ML-Basics repository. Our goal is to maintain a secure environment for machine learning education while protecting against common vulnerabilities.

## Supported Versions

We provide security updates for the following versions:

| Version | Supported          |
| ------- | ------------------ |
| Latest  | ✅                |
| < 1.0   | ❌                |

## Security Vulnerability Management

### Dependency Security

1. **Regular Updates**: All dependencies are regularly updated through automated Dependabot pull requests
2. **Security Scanning**: Automated security scans run on every push and pull request
3. **Critical Vulnerabilities**: Any critical vulnerabilities trigger immediate remediation

### Known Security Issues Fixed

As of 2025-09-23, the following critical vulnerabilities have been addressed:

#### PyTorch Vulnerabilities (CVE-2022-45907 and others)
- **Issue**: PyTorch version 1.6.0 contained 9 critical security vulnerabilities
- **Resolution**: Updated to PyTorch >= 2.0.0
- **Impact**: Remote code execution and denial of service attacks prevented

### Current Security Measures

1. **Dependency Management**
   - All dependencies pinned to secure minimum versions
   - Regular automated security updates via Dependabot
   - Weekly security scans using Safety, Bandit, and pip-audit

2. **Container Security**
   - Base images regularly updated
   - Non-root user configuration
   - Minimal package installation
   - Security tools pre-installed

3. **Code Security**
   - Static code analysis with Bandit
   - CodeQL analysis for vulnerability detection
   - No hardcoded secrets or credentials

## Security Tools

### Installed Security Tools

- **Safety**: Checks Python dependencies for known security vulnerabilities
- **Bandit**: Finds common security issues in Python code
- **pip-audit**: Audits Python packages for known vulnerabilities

### Running Security Scans Locally

```bash
# Install security tools
pip install safety bandit pip-audit

# Run Safety check
safety scan --file requirements-secure.txt

# Run Bandit security linter
bandit -r . -ll

# Run pip-audit
pip-audit --requirement requirements-secure.txt
```

## Best Practices for Contributors

### 1. Dependency Management
- Always use `requirements-secure.txt` for production deployments
- Never use unpinned dependencies
- Check for vulnerabilities before adding new dependencies

### 2. Code Security
- Never commit sensitive data (API keys, passwords, tokens)
- Use environment variables for configuration
- Validate all user inputs in Jupyter notebooks
- Sanitize file paths and system commands

### 3. Jupyter Notebook Security
- Be cautious when running notebooks from untrusted sources
- Review code cells before execution
- Avoid using `!` shell commands with user input
- Clear outputs containing sensitive information before committing

### 4. Data Security
- Use only public datasets for examples
- Never include personally identifiable information (PII)
- Anonymize any real-world data used in examples

## Incident Response

### Reporting Security Vulnerabilities

Please follow the guidelines in [SECURITY.md](SECURITY.md) for reporting security vulnerabilities.

### Response Timeline

- **Critical (Score 9.0-10.0)**: Response within 24 hours
- **High (Score 7.0-8.9)**: Response within 3 days
- **Medium (Score 4.0-6.9)**: Response within 7 days
- **Low (Score 0.1-3.9)**: Response within 14 days

## Automated Security Workflow

Our GitHub Actions workflow performs the following security checks:

1. **On Every Push/PR**:
   - Dependency vulnerability scanning
   - Static code analysis
   - Security policy compliance check

2. **Weekly Scheduled Scans**:
   - Comprehensive vulnerability assessment
   - Dependency update checks
   - Security report generation

3. **Monthly Reviews**:
   - Security policy review
   - Tool updates
   - Best practice updates

## Compliance

This project follows:
- OWASP Top 10 security practices
- GitHub Security Best Practices
- Python Security Guidelines (PEP 668)

## Security Contacts

For security concerns, please contact:
- Primary: Security team via GitHub Security Advisories
- Secondary: Repository maintainers

## Change Log

| Date | Change | Impact |
|------|--------|--------|
| 2025-09-23 | Updated PyTorch from 1.6.0 to 2.0+ | Fixed 9 critical vulnerabilities |
| 2025-09-23 | Added automated security scanning | Continuous vulnerability monitoring |
| 2025-09-23 | Implemented Dependabot | Automated dependency updates |
| 2025-09-23 | Added security workflow | CI/CD security integration |

---

*Last Updated: 2025-09-23*
*Next Review: 2025-10-23*