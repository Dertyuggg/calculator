from django.test import TestCase


class CalculatorViewTests(TestCase):
    def test_calculator_page_renders(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'id="display"')
        self.assertContains(response, 'Calculator')

