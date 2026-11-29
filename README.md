# AI Accessibility Audit Tool

An AI-powered tool for auditing web accessibility compliance, generating actionable reports (WCAG 2.1).

## Features
- **CLI**: Console, HTML, PDF, CSV reports
- **Web Interface**: Real-time audit via browser (Flask app)
- **REST API**: Programmatic access to reports (POST /api/audit)
- **Mock AI**: Simulates WCAG 2.1 checks with issue classification
- **Comprehensive**: 5+ report formats (console, HTML, PDF, CSV, web)
- **Docker**: Containerized deployment
- **Security**: Automated security scanning
- **Visual Reports**: Interactive pie charts with severity distribution
- **Remediation**: Actionable fixes for each issue
- **WCAG Grouping**: Categorized by WCAG guideline (1.1.1, 1.3.1, etc.)

## Usage
```bash
# CLI
ai-audit --url https://example.com

# Web Interface
python app.py
# Visit http://localhost:5000

# REST API
curl -X POST http://localhost:5000/api/audit -H "Content-Type: application/json" -d '{"url": "https://example.com"}'

# Docker

docker build -t ai-accessibility-audit .
docker run -p 5000:5000 ai-accessibility-audit
# Visit http://localhost:5000
```

## Report Output
- **WCAG Groups**: Issues categorized by WCAG guideline (e.g., 1.1.1, 1.3.1)
- **Visual Reports**: Interactive pie charts showing issue severity
- **All Formats**: Console, HTML, PDF, CSV, and web interface with remediation guidance