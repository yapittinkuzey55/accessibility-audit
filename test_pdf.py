import unittest
from pdf_report import generate_pdf_report
import os

class TestPDFReport(unittest.TestCase):
    def test_pdf_generation(self):
        issues = [{"issue": "Test issue", "severity": "high"}]
        url = "https://example.com"
        pdf_file = generate_pdf_report(issues, url)
        self.assertTrue(os.path.exists(pdf_file))
        os.remove(pdf_file)

if __name__ == '__main__':
    unittest.main()