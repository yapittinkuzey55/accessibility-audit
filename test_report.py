import unittest
from report_generator import generate_html_report

class TestReportGenerator(unittest.TestCase):
    def test_html_generation(self):
        issues = [{"issue": "Test issue", "severity": "high"}]
        url = "https://example.com"
        html = generate_html_report(issues, url)
        self.assertIn("Accessibility Report for https://example.com", html)
        self.assertIn("Test issue (high)", html)

if __name__ == '__main__':
    unittest.main()