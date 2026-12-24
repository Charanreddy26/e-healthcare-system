from django.test import TestCase
from .models import DemoCase
from .classifier import classify
class DashboardTests(TestCase):
    def test_index(self):
        response = self.client.get('/')
        self.assertContains(response, 'Educational simulation only')
    def test_valid_demo(self):
        response = self.client.post('/', dict(signal_a=.8, signal_b=.8, signal_c=.2))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(DemoCase.objects.count(), 1)
        self.assertContains(response, 'Pattern B')
    def test_invalid_input(self):
        response = self.client.post('/', dict(signal_a=2, signal_b=.8, signal_c=.2))
        self.assertEqual(response.status_code, 200)
        self.assertFalse(DemoCase.objects.exists())
    def test_model_rejects_nonfinite(self):
        with self.assertRaises(ValueError):
            classify([float('nan'), .1, .2])
    def test_reset_post(self):
        self.client.post('/', dict(signal_a=.8, signal_b=.8, signal_c=.2))
        self.assertEqual(self.client.get('/reset/').status_code, 405)
        self.assertEqual(self.client.post('/reset/').status_code, 302)
        self.assertFalse(DemoCase.objects.exists())
