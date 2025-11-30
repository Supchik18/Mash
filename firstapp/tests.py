"""
Тесты для представлений firstapp: public pages, аутентификация, cart flows и checkout.
"""
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from manager.models import BodyType, Manufacturer, CarModel, Car, Part, Sale, SaleItem
import json


class FirstAppViewsTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='u', password='p', email='u@example.com')

        # create minimal catalog objects
        self.body = BodyType.objects.create(name="Coupe")
        self.manufacturer = Manufacturer.objects.create(name="Make")
        self.car_model = CarModel.objects.create(manufacturer=self.manufacturer, name='C1', body_type=self.body, base_price=1000.0)
        self.car = Car.objects.create(car_model=self.car_model, vin='VIN1', year=2021, price=2000.0, status='in_stock')
        self.part = Part.objects.create(car_model=self.car_model, name='Filter', price=10.0, stock=5)

    def test_public_pages(self):
        resp = self.client.get(reverse('home'))
        self.assertEqual(resp.status_code, 200)

        resp = self.client.get(reverse('contact'))
        self.assertEqual(resp.status_code, 200)

    def test_catalog_requires_login(self):
        resp = self.client.get(reverse('catalog'))
        # redirect to login
        self.assertIn(resp.status_code, (302,))
        # login and try again
        self.client.login(username='u', password='p')
        resp = self.client.get(reverse('catalog'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'C1')

    def test_add_to_cart_and_cart_view(self):
        self.client.login(username='u', password='p')
        # add part
        resp = self.client.post(reverse('add_to_cart'), {'type': 'part', 'product_id': str(self.part.pk)})
        self.assertEqual(resp.status_code, 200)
        data = json.loads(resp.content)
        self.assertEqual(data['status'], 'success')
        cart = data['cart']
        key = f"part:{self.part.pk}"
        self.assertIn(key, cart)

        # add car
        resp = self.client.post(reverse('add_to_cart'), {'type': 'car', 'product_id': str(self.car.pk)})
        data = json.loads(resp.content)
        self.assertEqual(data['status'], 'success')
        key_car = f"car:{self.car.pk}"
        self.assertIn(key_car, data['cart'])

        # check cart page reads cookie
        # client preserves cookies set by previous responses
        resp = self.client.get(reverse('cart'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Filter')

    def test_update_cart_and_checkout(self):
        self.client.login(username='u', password='p')
        # prime cart cookie
        cart = {f"part:{self.part.pk}": 2, f"car:{self.car.pk}": 1}
        self.client.cookies['cart'] = json.dumps(cart)

        # update quantity invalid
        resp = self.client.post(reverse('update_cart'), {'type': 'part', 'product_id': str(self.part.pk), 'action': 'update_quantity', 'quantity': 'NaN'})
        self.assertEqual(resp.status_code, 400)

        # update quantity 1
        resp = self.client.post(reverse('update_cart'), {'type': 'part', 'product_id': str(self.part.pk), 'action': 'update_quantity', 'quantity': '1'})
        self.assertEqual(resp.status_code, 200)
        data = json.loads(resp.content)
        self.assertEqual(int(data['cart'][f"part:{self.part.pk}"]), 1)

        # perform checkout POST
        resp = self.client.post(reverse('checkout'), {'first_name': 'FN', 'last_name': 'LN', 'email': 'u@example.com'})
        # should redirect to order_history
        self.assertIn(resp.status_code, (302,))
        # verify sale created
        self.assertEqual(Sale.objects.filter(customer__email=self.user.email).count(), 1)
        sale = Sale.objects.filter(customer__email=self.user.email).first()
        self.assertGreater(sale.items.count(), 0)
