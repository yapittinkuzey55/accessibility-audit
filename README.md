# AI Accessibility Audit Tool

An AI-powered tool for auditing web accessibility compliance, generating actionable reports (WCAG 2.1).

## Features
- Analyzes HTML for accessibility issues (WCAG 2.1)
- Generates console, HTML, and PDF reports
- Mock AI model simulating real-world checks
- Detailed issue classification (e.g., WCAG 1.1.1)

## Installation
```bash
pip install ai-accessibility-audit
```

## Usage
```bash
ai-audit --url https://example.com
```

## Report Output
- Console: Detailed issue list
- File: `accessibility_report.html` (HTML format)
- File: `accessibility_report.pdf` (PDF format)