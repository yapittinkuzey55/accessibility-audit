import unittest
from report_generator import generate_html_report

class TestReportGenerator(unittest.TestCase):
    def test_remediation_in_html(self):
        issues = [{"issue": "Test", "severity": "high", "remediation": "Fix it"}]
        url = "https://example.com"
        html = generate_html_report(issues, url)
        self.assertIn("Fix it", html)

if __name__ == '__main__':
    unittest.main()