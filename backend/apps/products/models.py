from django.db import models

class ProductCategory(models.TextChoices):
    SOFTWARE = 'SOFTWARE', 'Software License'
    SUBSCRIPTION = 'SUBSCRIPTION', 'SaaS Subscription'
    CONSULTING = 'CONSULTING', 'Consulting & Implementation'
    HARDWARE = 'HARDWARE', 'Hardware'
    SERVICE = 'SERVICE', 'Maintenance & Support'
    OTHER = 'OTHER', 'Other'

class Product(models.Model):
    name = models.CharField(max_length=200)
    sku = models.CharField(max_length=100, unique=True)
    category = models.CharField(max_length=50, choices=ProductCategory.choices, default=ProductCategory.SOFTWARE)
    unit_price = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    tax_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=18.00) # GST %
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.sku}) - ${self.unit_price}"
