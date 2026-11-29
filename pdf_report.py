import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def generate_pdf_report(issues, url):
    filename = 'accessibility_report.pdf'
    c = canvas.Canvas(filename, pagesize=letter)
    c.drawString(100, 750, f"Accessibility Report for {url}")
    c.drawString(100, 730, "Issues Found:")
    y = 710
    for issue in issues:
        c.drawString(120, y, f"- {issue['issue']} ({issue['severity']})")
        y -= 20
    c.save()
    return filename