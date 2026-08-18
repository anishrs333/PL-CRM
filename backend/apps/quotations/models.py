from django.db import models
from apps.customers.models import Customer
from apps.sales.models import Opportunity
from apps.products.models import Product
from apps.employees.models import Employee

class QuotationStatus(models.TextChoices):
    DRAFT = 'DRAFT', 'Draft'
    SENT = 'SENT', 'Sent to Customer'
    ACCEPTED = 'ACCEPTED', 'Accepted'
    REJECTED = 'REJECTED', 'Rejected'
    EXPIRED = 'EXPIRED', 'Expired'

class Quotation(models.Model):
    quote_number = models.CharField(max_length=50, unique=True)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='quotations')
    opportunity = models.ForeignKey(Opportunity, on_delete=models.SET_NULL, null=True, blank=True, related_name='quotations')
    valid_until = models.DateField()
    version = models.PositiveIntegerField(default=1)
    status = models.CharField(max_length=20, choices=QuotationStatus.choices, default=QuotationStatus.DRAFT)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    tax_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0.00) # Total GST
    discount_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    notes = models.TextField(blank=True, null=True)
    terms_conditions = models.TextField(default="1. Quotation valid for 30 days.\n2. Payment terms: 50% advance, 50% upon delivery.")
    created_by = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def calculate_totals(self):
        from decimal import Decimal
        items = self.items.all()
        subtotal = Decimal('0.00')
        tax_total = Decimal('0.00')
        for item in items:
            item_sub = Decimal(str(item.quantity)) * Decimal(str(item.unit_price))
            item_tax = item_sub * (Decimal(str(item.tax_percentage)) / Decimal('100'))
            subtotal += item_sub
            tax_total += item_tax
        self.subtotal = subtotal
        self.tax_amount = tax_total
        self.total_amount = (self.subtotal + self.tax_amount) - Decimal(str(self.discount_amount))
        self.save()

    def __str__(self):
        return f"Quote #{self.quote_number} - {self.customer.company_name} (${self.total_amount})"

class QuotationItem(models.Model):
    quotation = models.ForeignKey(Quotation, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True)
    description = models.CharField(max_length=255)
    quantity = models.PositiveIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    tax_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=18.00)

    @property
    def item_subtotal(self):
        return self.quantity * self.unit_price

    @property
    def item_tax(self):
        return self.item_subtotal * (self.tax_percentage / 100)

    @property
    def item_total(self):
        return self.item_subtotal + self.item_tax

    def __str__(self):
        return f"{self.description} x {self.quantity}"
