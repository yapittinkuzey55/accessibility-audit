import unittest
from main import analyze_accessibility
import re

class TestAccessibilityAudit(unittest.TestCase):
    def test_wcag_grouping(self):
        result = analyze_accessibility("https://example.com")
        
        # Verify WCAG groups exist
        self.assertIn('wcag_groups', result)
        self.assertTrue(len(result['wcag_groups']) > 0)
        
        # Verify grouping by WCAG code
        wcag_groups = result['wcag_groups']
        self.assertIn('1.1.1', wcag_groups)
        self.assertIn('1.4.3', wcag_groups)
        self.assertIn('1.3.1', wcag_groups)
        
        # Verify issue counts per group
        self.assertEqual(len(wcag_groups['1.1.1']), 2)
        self.assertEqual(len(wcag_groups['1.4.3']), 1)
        self.assertEqual(len(wcag_groups['1.3.1']), 1)

if __name__ == '__main__':
    unittest.main()