from django.db import models
from django.utils import timezone
from django.conf import settings
from django.contrib.auth.models import User
import os

class BodyType(models.Model):
    """Тип кузова (вместо прежней Category)."""
    name = models.CharField(max_length=100, unique=True, verbose_name="Тип кузова")
    description = models.TextField(blank=True, verbose_name="Описание")

    class Meta:
        verbose_name = "Тип кузова"
        verbose_name_plural = "Типы кузова"

    def __str__(self):
        return self.name


class Manufacturer(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Производитель")
    country = models.CharField(max_length=100, blank=True, verbose_name="Страна")
    website = models.URLField(blank=True, verbose_name="Веб-сайт")

    class Meta:
        verbose_name = "Производитель"
        verbose_name_plural = "Производители"

    def __str__(self):
        return self.name


class CarModel(models.Model):
    """Модель автомобиля (например, Camry)."""
    manufacturer = models.ForeignKey(Manufacturer, on_delete=models.PROTECT, related_name='models', verbose_name="Производитель")
    name = models.CharField(max_length=200, verbose_name="Модель")
    body_type = models.ForeignKey(BodyType, on_delete=models.PROTECT, related_name='car_models', verbose_name="Тип кузова")
    seats = models.PositiveSmallIntegerField(default=5, verbose_name="Число мест")
    doors = models.PositiveSmallIntegerField(default=4, verbose_name="Дверей")
    engine = models.CharField(max_length=100, blank=True, verbose_name="Двигатель")
    base_price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Базовая цена")
    description = models.TextField(blank=True, verbose_name="Описание")
    image = models.ImageField(upload_to='cars/models/', blank=True, verbose_name="Изображение модели")

    class Meta:
        verbose_name = "Модель автомобиля"
        verbose_name_plural = "Модели автомобилей"

    def __str__(self):
        return f"{self.manufacturer} {self.name}"

class Part(models.Model):
    car_model = models.ForeignKey(CarModel, on_delete=models.CASCADE, related_name="parts")
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "Запчасть"
        verbose_name_plural = "Запчасти"

    def __str__(self):
        return f"{self.name} ({self.car_model})"


class Car(models.Model):
    """Конкретный автомобиль в инвентаре (имеет VIN)."""
    STATUS_CHOICES = (
        ('in_stock', 'В наличии'),
        ('reserved', 'Зарезервирован'),
        ('sold', 'Продан'),
    )
    car_model = models.ForeignKey(CarModel, on_delete=models.PROTECT, related_name='cars', verbose_name="Модель")
    vin = models.CharField(max_length=50, unique=True, verbose_name="VIN")
    year = models.PositiveSmallIntegerField(verbose_name="Год выпуска")
    color = models.CharField(max_length=100, blank=True, verbose_name="Цвет")
    mileage = models.PositiveIntegerField(default=0, verbose_name="Пробег (км)")
    price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Цена")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='in_stock', verbose_name="Статус")
    added_at = models.DateTimeField(default=timezone.now, verbose_name="Добавлен в инвентарь")
    image = models.ImageField(upload_to='cars/units/', blank=True, verbose_name="Изображение")
    notes = models.TextField(blank=True, verbose_name="Заметки")

    class Meta:
        verbose_name = "Автомобиль"
        verbose_name_plural = "Автомобили"

    def __str__(self):
        return f"{self.car_model} ({self.vin})"


class Customer(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="Имя")
    last_name = models.CharField(max_length=100, verbose_name="Фамилия")
    email = models.EmailField(unique=True, verbose_name="Email")
    phone = models.CharField(max_length=20, blank=True, verbose_name="Телефон")
    address = models.TextField(blank=True, verbose_name="Адрес")
    driver_license = models.CharField(max_length=50, blank=True, verbose_name="Водительское удостоверение")

    class Meta:
        verbose_name = "Клиент"
        verbose_name_plural = "Клиенты"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Sale(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Ожидает'),
        ('confirmed', 'Подтвержён'),
        ('completed', 'Завершён'),
        ('canceled', 'Отменён'),
    )
    customer = models.ForeignKey(User, on_delete=models.PROTECT, related_name='sales', verbose_name="Клиент")
    salesperson = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, verbose_name="Менеджер")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="Дата продажи")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Статус")
    total_price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Итоговая сумма")
    payment_method = models.CharField(max_length=100, blank=True, verbose_name="Способ оплаты")
    notes = models.TextField(blank=True, verbose_name="Примечания")

    class Meta:
        verbose_name = "Продажа"
        verbose_name_plural = "Продажи"

    def __str__(self):
        return f"Продажа #{self.id} — {self.customer}"


class SaleItem(models.Model):
    sale = models.ForeignKey(Sale, on_delete=models.CASCADE, related_name='items')

    car = models.ForeignKey(Car, null=True, blank=True, on_delete=models.SET_NULL)
    part = models.ForeignKey(Part, null=True, blank=True, on_delete=models.SET_NULL)

    price_at_sale = models.DecimalField(max_digits=12, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        if self.car:
            return f"Авто: {self.car}"
        if self.part:
            return f"Запчасть: {self.part.name}"
        return "Неизвестный товар"


class Review(models.Model):
    car_model = models.ForeignKey(CarModel, on_delete=models.PROTECT, related_name='reviews', verbose_name="Модель автомобиля")
    customer = models.ForeignKey(User, on_delete=models.PROTECT, related_name='reviews', verbose_name="Клиент")
    rating = models.PositiveSmallIntegerField(verbose_name="Рейтинг (1-5)", choices=[(i, str(i)) for i in range(1, 6)])
    comment = models.TextField(blank=True, verbose_name="Комментарий")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="Дата отзыва")

    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"

    def __str__(self):
        return f"Отзыв на {self.car_model} от {self.customer}"


class ServiceRecord(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='service_records', verbose_name="Автомобиль")
    date = models.DateField(verbose_name="Дата обслуживания")
    description = models.TextField(verbose_name="Описание работ")
    cost = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="Стоимость")
    mileage = models.PositiveIntegerField(verbose_name="Пробег при обслуживании")

    class Meta:
        verbose_name = "Запись обслуживания"
        verbose_name_plural = "Записи обслуживания"

    def __str__(self):
        return f"Обслуживание {self.car} — {self.date}"
    
def backup_path(instance, filename):
    return f"backups/{filename}"

class BackupFile(models.Model):
    file = models.FileField(upload_to=backup_path)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return os.path.basename(self.file.name)
    
class Log(models.Model):

    created_at = models.DateTimeField(default=timezone.now)
    message = models.TextField(blank=True, verbose_name="Сообщение лога")
    table = models.TextField(blank=True, verbose_name="Таблица")

    class Meta:
        verbose_name = "Лог"
        verbose_name_plural = "Логи"

    def __str__(self):
        return f"{self.table}: {self.message} - {self.created_at}"