"""
Добавлены базовые unit-тесты для моделей manager.
Покрытие: __str__ для основных моделей, создание Sale и SaleItem, BackupFile/Log.
"""
from django.test import TestCase
from django.contrib.auth.models import User
from .models import (
    BodyType,
    Manufacturer,
    CarModel,
    Car,
    Part,
    Customer,
    Sale,
    SaleItem,
    Review,
    ServiceRecord,
    BackupFile,
    Log,
)
from django.core.files.base import ContentFile
from django.utils import timezone


class ManagerModelsTestCase(TestCase):
    def setUp(self):
        self.body = BodyType.objects.create(name="Sedan", description="Test sedan")
        self.manufacturer = Manufacturer.objects.create(name="AcmeCars", country="RU")
        self.car_model = CarModel.objects.create(
            manufacturer=self.manufacturer,
            name="ModelX",
            body_type=self.body,
            seats=5,
            doors=4,
            base_price=10000.00,
        )
        self.car = Car.objects.create(
            car_model=self.car_model,
            vin="VIN123",
            year=2020,
            price=15000.00,
            status='in_stock'
        )
        self.part = Part.objects.create(car_model=self.car_model, name="Brake", price=50.0, stock=10)
        self.user = User.objects.create_user(username='testuser', password='pass', email='u@example.com')

    def test_str_methods(self):
        self.assertEqual(str(self.body), "Sedan")
        self.assertEqual(str(self.manufacturer), "AcmeCars")
        self.assertIn("ModelX", str(self.car_model))
        self.assertIn("VIN123", str(self.car))
        self.assertIn("Brake", str(self.part))

    def test_customer_and_sale_flow(self):
        # Customer model (separate from auth User)
        customer = Customer.objects.create(first_name='Ivan', last_name='Ivanov', email='ivan@example.com')
        self.assertIn('Ivan', str(customer))

        # Create a sale for auth user
        sale = Sale.objects.create(customer=self.user, total_price=0)
        self.assertIn(str(self.user.username), str(sale))

        # Add sale items
        si_car = SaleItem.objects.create(sale=sale, car=self.car, price_at_sale=self.car.price, quantity=1)
        si_part = SaleItem.objects.create(sale=sale, part=self.part, price_at_sale=self.part.price, quantity=2)

        # Recalculate total
        sale.total_price = sum([si_car.price_at_sale * si_car.quantity, si_part.price_at_sale * si_part.quantity])
        sale.save()

        self.assertEqual(sale.items.count(), 2)
        self.assertEqual(float(sale.total_price), float(self.car.price + self.part.price * 2))

    def test_review_and_service(self):
        review = Review.objects.create(car_model=self.car_model, customer=self.user, rating=5, comment='Great')
        self.assertIn('Great', review.comment)
        self.assertIn(str(self.user), str(review))

        sr = ServiceRecord.objects.create(car=self.car, date=timezone.now().date(), description='Oil change', cost=30.0, mileage=10000)
        self.assertIn('Oil change', sr.description)
        self.assertIn(str(self.car), str(sr))

    def test_backupfile_and_log(self):
        # BackupFile: use ContentFile to simulate upload
        bf = BackupFile.objects.create(file=ContentFile(b"data", name='mybackup.dump'))
        self.assertEqual(str(bf), 'mybackup.dump')

        log = Log.objects.create(message='Created test', table='manager.car', object_id='1', action='INSERT')
        # __str__ should include table and action display
        self.assertIn('manager.car', str(log))
        # action display for INSERT is 'Создано'
        self.assertIn(log.get_action_display(), str(log))
