<!-- BEGIN MICROSOFT SECURITY.MD V0.0.5 BLOCK -->

## Security

Microsoft takes the security of our software products and services seriously, which includes all source code repositories managed through our GitHub organizations, which include [Microsoft](https://github.com/Microsoft), [Azure](https://github.com/Azure), [DotNet](https://github.com/dotnet), [AspNet](https://github.com/aspnet), [Xamarin](https://github.com/xamarin), and [our GitHub organizations](https://opensource.microsoft.com/).

If you believe you have found a security vulnerability in any Microsoft-owned repository that meets [Microsoft's definition of a security vulnerability](https://docs.microsoft.com/en-us/previous-versions/tn-archive/cc751383(v=technet.10)), please report it to us as described below.

## Reporting Security Issues

**Please do not report security vulnerabilities through public GitHub issues.**

Instead, please report them to the Microsoft Security Response Center (MSRC) at [https://msrc.microsoft.com/create-report](https://msrc.microsoft.com/create-report).

If you prefer to submit without logging in, send email to [secure@microsoft.com](mailto:secure@microsoft.com).  If possible, encrypt your message with our PGP key; please download it from the [Microsoft Security Response Center PGP Key page](https://www.microsoft.com/en-us/msrc/pgp-key-msrc).

You should receive a response within 24 hours. If for some reason you do not, please follow up via email to ensure we received your original message. Additional information can be found at [microsoft.com/msrc](https://www.microsoft.com/msrc). 

Please include the requested information listed below (as much as you can provide) to help us better understand the nature and scope of the possible issue:

  * Type of issue (e.g. buffer overflow, SQL injection, cross-site scripting, etc.)
  * Full paths of source file(s) related to the manifestation of the issue
  * The location of the affected source code (tag/branch/commit or direct URL)
  * Any special configuration required to reproduce the issue
  * Step-by-step instructions to reproduce the issue
  * Proof-of-concept or exploit code (if possible)
  * Impact of the issue, including how an attacker might exploit the issue

This information will help us triage your report more quickly.

If you are reporting for a bug bounty, more complete reports can contribute to a higher bounty award. Please visit our [Microsoft Bug Bounty Program](https://microsoft.com/msrc/bounty) page for more details about our active programs.

## Preferred Languages

We prefer all communications to be in English.

## Policy

Microsoft follows the principle of [Coordinated Vulnerability Disclosure](https://www.microsoft.com/en-us/msrc/cvd).

<!-- END MICROSOFT SECURITY.MD BLOCK -->

## Additional Security Guidelines for ml-basics

### Dependency Management

- **Regular Updates**: All dependencies should be updated to their latest stable versions quarterly
- **Security Scanning**: Run `python security_scan.py` before each commit
- **Requirements File**: Keep `requirements.txt` updated with minimum secure versions
- **Virtual Environments**: Always use virtual environments for isolation

### Code Security Practices

#### Jupyter Notebooks
- Avoid using dangerous functions like `eval()`, `exec()`, or `compile()`
- Validate all user inputs before processing
- Use secure random number generation for any cryptographic operations
- Clear output cells containing sensitive data before committing

#### Data Handling
- Never commit datasets containing personally identifiable information (PII)
- Use environment variables for API keys and credentials
- Implement proper access controls for sensitive operations
- Sanitize file paths and inputs to prevent path traversal attacks

### Security Tools Configuration

- **Bandit**: Python security linter configured via `.bandit` file
- **Safety**: Checks Python dependencies for known security vulnerabilities
- **Security Scanner**: Custom scanner in `security_scan.py` for project-specific checks

### Vulnerability Response

1. **Detection**: Run security scans regularly
2. **Assessment**: Evaluate severity and impact
3. **Remediation**: Apply fixes prioritizing high-severity issues
4. **Verification**: Re-run scans to confirm fixes
5. **Documentation**: Update this file with new security measures

### Recommended Security Headers for Web Applications

If deploying notebooks as web applications, implement these security headers:
- Content-Security-Policy
- X-Content-Type-Options: nosniff
- X-Frame-Options: DENY
- X-XSS-Protection: 1; mode=block
- Strict-Transport-Security

### Security Checklist

Before committing code:
- [ ] Run `python security_scan.py`
- [ ] Update dependencies to latest secure versions
- [ ] Remove any hardcoded credentials or API keys
- [ ] Clear sensitive output from notebooks
- [ ] Validate all user inputs
- [ ] Review code for dangerous functions

### Contact for Security Issues

For security issues specific to this repository's code (not Microsoft products):
- Create a private security advisory in this repository
- Or email the maintainers directly with encrypted communication when possible