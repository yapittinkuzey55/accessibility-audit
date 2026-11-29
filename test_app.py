import unittest
from app import app
import json

class TestAPIWCAG(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()

    def test_api_wcag_links(self):
        response = self.app.post('/api/audit', json={'url': 'https://example.com'})
        data = json.loads(response.data)
        for issue in data['issues']:
            self.assertIn('wcag_url', issue)
            self.assertTrue(issue['wcag_url'].startswith('https://www.w3.org/'))

if __name__ == '__main__':
    unittest.main()