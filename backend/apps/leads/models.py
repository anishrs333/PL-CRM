from django.db import models
from apps.employees.models import Employee

class LeadSource(models.TextChoices):
    WEBSITE = 'WEBSITE', 'Website'
    REFERRAL = 'REFERRAL', 'Referral'
    COLD_CALL = 'COLD_CALL', 'Cold Call'
    SOCIAL_MEDIA = 'SOCIAL_MEDIA', 'Social Media'
    PARTNER = 'PARTNER', 'Partner'
    OTHER = 'OTHER', 'Other'

class LeadStatus(models.TextChoices):
    NEW = 'NEW', 'New'
    CONTACTED = 'CONTACTED', 'Contacted'
    QUALIFIED = 'QUALIFIED', 'Qualified'
    PROPOSAL_SENT = 'PROPOSAL_SENT', 'Proposal Sent'
    NEGOTIATING = 'NEGOTIATING', 'Negotiating'
    CONVERTED = 'CONVERTED', 'Converted'
    LOST = 'LOST', 'Lost'

class LeadPriority(models.TextChoices):
    LOW = 'LOW', 'Low'
    MEDIUM = 'MEDIUM', 'Medium'
    HIGH = 'HIGH', 'High'

class Lead(models.Model):
    name = models.CharField(max_length=200)
    company = models.CharField(max_length=200, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=50, blank=True, null=True)
    source = models.CharField(max_length=50, choices=LeadSource.choices, default=LeadSource.WEBSITE)
    status = models.CharField(max_length=50, choices=LeadStatus.choices, default=LeadStatus.NEW)
    priority = models.CharField(max_length=20, choices=LeadPriority.choices, default=LeadPriority.MEDIUM)
    assigned_to = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_leads')
    expected_value = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    notes = models.TextField(blank=True, null=True)
    is_converted = models.BooleanField(default=False)
    converted_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - {self.company or 'Personal'} ({self.status})"
