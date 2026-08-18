from django.db import models
from apps.customers.models import Customer
from apps.leads.models import Lead
from apps.employees.models import Employee

class DealStage(models.TextChoices):
    PROSPECTING = 'PROSPECTING', 'Prospecting'
    QUALIFICATION = 'QUALIFICATION', 'Qualification'
    PROPOSAL = 'PROPOSAL', 'Proposal / Price Quote'
    NEGOTIATION = 'NEGOTIATION', 'Negotiation'
    CLOSED_WON = 'CLOSED_WON', 'Closed Won'
    CLOSED_LOST = 'CLOSED_LOST', 'Closed Lost'

class Opportunity(models.Model):
    title = models.CharField(max_length=200)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='opportunities')
    lead = models.ForeignKey(Lead, on_delete=models.SET_NULL, null=True, blank=True, related_name='opportunities')
    stage = models.CharField(max_length=50, choices=DealStage.choices, default=DealStage.PROSPECTING)
    amount = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    probability = models.IntegerField(default=50) # Percentage 0-100
    expected_close_date = models.DateField(blank=True, null=True)
    assigned_to = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_opportunities')
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} - ${self.amount} ({self.stage})"
