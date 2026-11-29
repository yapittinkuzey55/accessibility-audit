import unittest
from main import analyze_accessibility

class TestAccessibilityAudit(unittest.TestCase):
    def test_remediation(self):
        result = analyze_accessibility("https://example.com")
        for issue in result['issues']:
            self.assertIn('remediation', issue)
            self.assertTrue(len(issue['remediation']) > 0)

if __name__ == '__main__':
    unittest.main()