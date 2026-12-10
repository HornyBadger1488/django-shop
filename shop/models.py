
from django.db import models
from django.contrib.auth.models import User


class Product(models.Model):

    STATUS_CHOICES = [
        ('pending', 'На проверке'),
        ('published', 'Опубликован'),
        ('rejected', 'Отклонён'),
    ]

    CATEGORY_CHOICES = [
        ('components', 'Комплектующие для ПК'),
        ('laptops', 'Ноутбуки'),
        ('peripherals', 'Периферия'),
        ('other', 'Прочее'),
    ]

    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='products',
        null=True,
        blank=True
    )

    image = models.ImageField(
        upload_to='products/',
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default='other'
    )

    def __str__(self):
        return self.name
