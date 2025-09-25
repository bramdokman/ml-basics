#!/usr/bin/env python3
"""
Security vulnerability scanner for ml-basics repository
Performs comprehensive security checks on dependencies and code
"""

import json
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Tuple

class SecurityScanner:
    def __init__(self):
        self.vulnerabilities = []
        self.recommendations = []
        self.project_root = Path.cwd()

    def check_notebooks_for_issues(self) -> List[Dict]:
        """Scan Jupyter notebooks for potential security issues"""
        issues = []
        notebook_files = list(self.project_root.glob("*.ipynb"))

        dangerous_patterns = [
            ("eval(", "Use of eval() is dangerous - can execute arbitrary code"),
            ("exec(", "Use of exec() is dangerous - can execute arbitrary code"),
            ("pickle.load", "Pickle can execute arbitrary code when loading"),
            ("subprocess.call", "Subprocess without proper sanitization is risky"),
            ("os.system", "os.system() can be vulnerable to command injection"),
            ("__import__", "Dynamic imports can be security risks"),
            ("compile(", "compile() can execute arbitrary code"),
        ]

        for notebook in notebook_files:
            try:
                with open(notebook, 'r', encoding='utf-8') as f:
                    content = f.read()
                    for pattern, description in dangerous_patterns:
                        if pattern in content:
                            issues.append({
                                "file": str(notebook),
                                "issue": pattern,
                                "severity": "HIGH",
                                "description": description
                            })
            except Exception as e:
                print(f"Error scanning {notebook}: {e}")

        return issues

    def check_dependency_versions(self) -> List[Dict]:
        """Check for outdated or vulnerable dependencies"""
        vulnerabilities = []

        # Known vulnerable package versions (simplified check)
        vulnerable_packages = {
            "tensorflow": {"vulnerable": ["<2.11.0"], "reason": "Multiple CVEs fixed in 2.11.0+"},
            "pillow": {"vulnerable": ["<10.0.0"], "reason": "Security fixes in 10.0.0+"},
            "numpy": {"vulnerable": ["<1.22.0"], "reason": "Security improvements in 1.22.0+"},
            "jupyter": {"vulnerable": ["<1.0.0"], "reason": "Security updates"},
            "notebook": {"vulnerable": ["<6.5.0"], "reason": "XSS and other vulnerabilities fixed"},
        }

        # Check requirements.txt
        req_file = self.project_root / "requirements.txt"
        if req_file.exists():
            with open(req_file, 'r') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#'):
                        for pkg, info in vulnerable_packages.items():
                            if pkg in line.lower():
                                vulnerabilities.append({
                                    "package": pkg,
                                    "severity": "MEDIUM",
                                    "reason": info["reason"],
                                    "recommendation": f"Update {pkg} to latest stable version"
                                })

        return vulnerabilities

    def generate_security_report(self) -> Dict:
        """Generate comprehensive security report"""
        report = {
            "scan_date": subprocess.check_output(['date']).decode().strip(),
            "project": "ml-basics",
            "notebook_issues": self.check_notebooks_for_issues(),
            "dependency_vulnerabilities": self.check_dependency_versions(),
            "recommendations": [
                "Keep all dependencies updated to latest stable versions",
                "Avoid using eval(), exec(), or other dangerous functions",
                "Use virtual environments to isolate dependencies",
                "Implement input validation for all user inputs",
                "Regular security audits using tools like bandit and safety",
                "Enable dependabot or similar for automatic dependency updates",
                "Use secure random number generation for any cryptographic purposes",
                "Implement proper access controls for sensitive operations"
            ]
        }

        # Count severity levels
        high_count = len([i for i in report["notebook_issues"] if i["severity"] == "HIGH"])
        medium_count = len([i for i in report["dependency_vulnerabilities"] if i["severity"] == "MEDIUM"])

        report["summary"] = {
            "total_issues": len(report["notebook_issues"]) + len(report["dependency_vulnerabilities"]),
            "high_severity": high_count,
            "medium_severity": medium_count,
            "low_severity": 0
        }

        return report

    def run_scan(self) -> None:
        """Run complete security scan"""
        print("🔍 Starting security scan for ml-basics...")
        report = self.generate_security_report()

        # Save report
        with open("security_report.json", "w") as f:
            json.dump(report, f, indent=2)

        # Print summary
        print(f"\n📊 Security Scan Summary")
        print(f"{'='*50}")
        print(f"Total Issues Found: {report['summary']['total_issues']}")
        print(f"  - High Severity: {report['summary']['high_severity']}")
        print(f"  - Medium Severity: {report['summary']['medium_severity']}")
        print(f"  - Low Severity: {report['summary']['low_severity']}")

        if report["notebook_issues"]:
            print(f"\n⚠️  Notebook Security Issues:")
            for issue in report["notebook_issues"]:
                print(f"  - {issue['file']}: {issue['issue']} - {issue['description']}")

        if report["dependency_vulnerabilities"]:
            print(f"\n📦 Dependency Vulnerabilities:")
            for vuln in report["dependency_vulnerabilities"]:
                print(f"  - {vuln['package']}: {vuln['reason']}")

        print(f"\n💡 Recommendations:")
        for rec in report["recommendations"][:5]:
            print(f"  - {rec}")

        print(f"\n✅ Full report saved to security_report.json")

        return report["summary"]["total_issues"]

if __name__ == "__main__":
    scanner = SecurityScanner()
    exit_code = scanner.run_scan()
    sys.exit(0 if exit_code == 0 else 1)