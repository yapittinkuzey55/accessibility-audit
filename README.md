# AI Accessibility Audit Tool

An AI-powered tool for auditing web accessibility compliance, generating actionable reports (WCAG 2.1).

## Features
- **CLI**: Console, HTML, PDF reports
- **Web Interface**: Real-time audit via browser (Flask app)
- **Mock AI**: Simulates WCAG 2.1 checks with issue classification
- **Comprehensive**: 4+ report formats (console, HTML, PDF, web)
- **Docker**: Containerized deployment for easy scaling

## Installation
```bash
pip install ai-accessibility-audit
```

## Usage
```bash
# CLI
ai-audit --url https://example.com

# Web Interface
python app.py
# Visit http://localhost:5000

# Docker

docker build -t ai-accessibility-audit .
docker run -p 5000:5000 ai-accessibility-audit
# Visit http://localhost:5000
```

## Report Output
- Console: Detailed issue list
- File: `accessibility_report.html` (HTML)
- File: `accessibility_report.pdf` (PDF)
- Web: Interactive report at `http://localhost:5000`