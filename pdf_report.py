from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter


def generate_pdf_report(issues, url):
    pdf_path = f"report_{url.replace('://', '_').replace('/', '_')}.pdf"
    c = canvas.Canvas(pdf_path, pagesize=letter)
    c.drawString(100, 750, "Accessibility Audit Report")
    c.drawString(100, 730, f"URL: {url}")
    c.drawString(100, 710, "Issues:")
    y = 690
    for i, issue in enumerate(issues):
        c.drawString(120, y, f"{i+1}. {issue['issue']} (Severity: {issue['severity']})")
        y -= 20
    c.save()
    return pdf_path