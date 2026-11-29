import unittest
from main import analyze_accessibility

class TestAccessibilityAudit(unittest.TestCase):
    def test_analyze(self):
        result = analyze_accessibility("https://example.com")
        self.assertIn("issues", result)
        self.assertGreater(len(result["issues"]), 0)

if __name__ == '__main__':
    unittest.main()