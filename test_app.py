from flask import Flask
import unittest
from app import app
import json

class TestWebApp(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()

    def test_index(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)

    def test_audit(self):
        response = self.app.post('/audit', data={'url': 'https://example.com'})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Accessibility Report', response.data)

    def test_api_audit(self):
        response = self.app.post('/api/audit', json={'url': 'https://example.com'})
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn('issues', data)

if __name__ == '__main__':
    unittest.main()