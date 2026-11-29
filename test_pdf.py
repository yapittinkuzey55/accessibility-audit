import unittest
from pdf_report import generate_pdf_report
import os

class TestPDFReport(unittest.TestCase):
    def test_remediation_in_pdf(self):
        issues = [{"issue": "Test", "severity": "high", "remediation": "Fix it"}]
        url = "https://example.com"
        pdf_file = generate_pdf_report(issues, url)
        self.assertTrue(os.path.exists(pdf_file))
        with open(pdf_file, 'rb') as f:
            self.assertIn(b'Fix it', f.read())
        os.remove(pdf_file)

if __name__ == '__main__':
    unittest.main()