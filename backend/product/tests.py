from django.test import TestCase
from rest_framework.test import APIClient

from .models import Product

# Create your tests here.
class ProductEndpointTests(TestCase):
    def test_product_endpoint_includes_discount(self):
        Product.objects.create(name='Test product', content='Test content', price='10.00')

        response = APIClient().get('/product/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['my_discount'], '5.00')
