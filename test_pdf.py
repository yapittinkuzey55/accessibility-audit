import unittest
from pdf_report import generate_pdf_report

class TestPDFReport(unittest.TestCase):
    def test_remediation_in_pdf(self):
        issues = ["Fix it", "Another issue"]
        url = "http://example.com"
        pdf_file = generate_pdf_report(issues, url)
        with open(pdf_file, 'rb') as f:
            self.assertIn(b'1. Fix it', f.read())