from django.db import models
from apps.leads.models import Lead
from apps.customers.models import Customer
from apps.sales.models import Opportunity
from apps.employees.models import Employee

class FollowupType(models.TextChoices):
    CALL = 'CALL', 'Phone Call'
    MEETING = 'MEETING', 'In-Person / Online Meeting'
    EMAIL = 'EMAIL', 'Email'
    DEMO = 'DEMO', 'Product Demo'

class FollowupStatus(models.TextChoices):
    PENDING = 'PENDING', 'Pending'
    COMPLETED = 'COMPLETED', 'Completed'
    CANCELLED = 'CANCELLED', 'Cancelled'
    RESCHEDULED = 'RESCHEDULED', 'Rescheduled'

class Followup(models.Model):
    title = models.CharField(max_length=200)
    type = models.CharField(max_length=20, choices=FollowupType.choices, default=FollowupType.CALL)
    lead = models.ForeignKey(Lead, on_delete=models.SET_NULL, null=True, blank=True, related_name='followups')
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True, related_name='followups')
    opportunity = models.ForeignKey(Opportunity, on_delete=models.SET_NULL, null=True, blank=True, related_name='followups')
    scheduled_time = models.DateTimeField()
    status = models.CharField(max_length=20, choices=FollowupStatus.choices, default=FollowupStatus.PENDING)
    notes = models.TextField(blank=True, null=True)
    assigned_to = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True, related_name='followups')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.type} - {self.title} ({self.status})"
