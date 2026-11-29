# AI Accessibility Audit Tool

An AI-powered tool for generating detailed accessibility reports with direct links to WCAG guidelines.

## Features
- **WCAG Links**: Direct links to W3C guidelines for each issue (e.g., [WCAG 1.1.1](https://www.w3.org/WAI/WCAG21/Understanding/non-text-content.html))
- **Comprehensive Reporting**: 5+ output formats (CLI, HTML, PDF, CSV, Web)
- **Remediation Guidance**: Actionable fixes for every issue
- **API Integration**: Programmatic access via `/api/audit`
- **WCAG Grouping**: Issues categorized by WCAG guideline code

## Usage
```bash
# Generate report with WCAG links
ai-audit --url https://example.com
```

## Report Example
> **Missing alt text (WCAG 1.1.1)**
> [Link to WCAG 1.1.1](https://www.w3.org/WAI/WCAG21/Understanding/non-text-content.html)
> *Remediation: Add descriptive alt text to all images.*