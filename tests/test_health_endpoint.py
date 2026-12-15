import unittest

try:
    from app import app
    APP_AVAILABLE = True
except Exception:
    APP_AVAILABLE = False
    app = None


@unittest.skipUnless(APP_AVAILABLE, "Flask app dependencies not installed")
class TestHealthEndpoint(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_health_endpoint_returns_status(self):
        response = self.client.get('/api/health')
        self.assertIn(response.status_code, (200, 503))
        data = response.get_json()
        self.assertIn('status', data)
        self.assertIn('database', data)
        self.assertIn('model_loaded', data)
        self.assertEqual(data.get('service'), 'exohabitat-ai')


if __name__ == '__main__':
    unittest.main()
