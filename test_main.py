import unittest
from main import analyze_accessibility

class TestWCAGLinks(unittest.TestCase):
    def test_wcag_urls(self):
        result = analyze_accessibility("https://example.com")
        for issue in result['issues']:
            self.assertIn('wcag_url', issue)
            self.assertTrue(issue['wcag_url'].startswith('https://www.w3.org/'))

if __name__ == '__main__':
    unittest.main()