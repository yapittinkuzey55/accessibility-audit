import unittest
from csv_report import generate_csv_report
import os

class TestCSVReport(unittest.TestCase):
    def test_csv_generation(self):
        issues = [{
            'issue': 'Test issue',
            'severity': 'high',
            'remediation': 'Fix it'
        }]
        csv_file = generate_csv_report(issues, 'https://example.com')
        self.assertTrue(os.path.exists(csv_file))
        with open(csv_file, 'r') as f:
            self.assertIn('Test issue', f.read())
        os.remove(csv_file)

if __name__ == '__main__':
    unittest.main()