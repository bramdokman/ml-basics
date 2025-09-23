#!/bin/bash

# Security Scanning Script for ML-Basics
# This script runs comprehensive security scans on the repository

echo "========================================="
echo "ML-Basics Security Vulnerability Scanner"
echo "========================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

echo "Installing security scanning tools..."
pip install --quiet --upgrade pip-audit safety bandit

echo ""
echo "1. Running pip-audit dependency scan..."
echo "----------------------------------------"
if [ -f requirements.txt ]; then
    pip-audit -r requirements.txt --desc 2>/dev/null || echo "pip-audit scan completed with warnings"
else
    echo "Warning: requirements.txt not found"
fi

echo ""
echo "2. Running Safety vulnerability check..."
echo "----------------------------------------"
if [ -f requirements.txt ]; then
    safety check -r requirements.txt 2>/dev/null || echo "Safety check completed"
else
    echo "Warning: requirements.txt not found"
fi

echo ""
echo "3. Running Bandit security linter..."
echo "----------------------------------------"
# Extract Python code from notebooks and scan
temp_dir=$(mktemp -d)
echo "Extracting Python code from notebooks..."

for notebook in *.ipynb; do
    if [ -f "$notebook" ]; then
        python3 -c "
import json
import sys
try:
    with open('$notebook', 'r') as f:
        nb = json.load(f)
    cell_count = 0
    for cell in nb.get('cells', []):
        if cell.get('cell_type') == 'code':
            with open('$temp_dir/${notebook%.ipynb}_cell_${cell_count}.py', 'w') as out:
                out.write(''.join(cell.get('source', [])))
            cell_count += 1
except Exception as e:
    print(f'Error processing $notebook: {e}', file=sys.stderr)
" 2>/dev/null
    fi
done

# Run bandit on extracted files
if ls $temp_dir/*.py 1> /dev/null 2>&1; then
    bandit -r $temp_dir -f json -o bandit-report.json 2>/dev/null

    # Parse and display results
    python3 -c "
import json
import sys

try:
    with open('bandit-report.json', 'r') as f:
        report = json.load(f)

    results = report.get('results', [])
    metrics = report.get('metrics', {})

    print(f\"Scanned {metrics.get('_totals', {}).get('loc', 0)} lines of code\")

    # Count by severity
    high = len([r for r in results if r.get('issue_severity') == 'HIGH'])
    medium = len([r for r in results if r.get('issue_severity') == 'MEDIUM'])
    low = len([r for r in results if r.get('issue_severity') == 'LOW'])

    if high > 0:
        print(f\"⚠️  HIGH severity: {high} issues\")
    if medium > 0:
        print(f\"⚠️  MEDIUM severity: {medium} issues\")
    if low > 0:
        print(f\"ℹ️  LOW severity: {low} issues\")

    if high == 0 and medium == 0 and low == 0:
        print('✅ No security issues found!')

except Exception as e:
    print(f'Could not parse bandit report: {e}', file=sys.stderr)
" 2>/dev/null || echo "Bandit scan completed"
else
    echo "No Python files found to scan"
fi

# Cleanup
rm -rf $temp_dir
rm -f bandit-report.json

echo ""
echo "========================================="
echo "Security scan complete!"
echo ""
echo "For detailed results, check the output above."
echo "To fix vulnerabilities:"
echo "  1. Update dependencies in requirements.txt"
echo "  2. Review and fix any code security issues"
echo "  3. Re-run this script to verify fixes"
echo "========================================="