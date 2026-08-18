from rest_framework import serializers
from .models import Followup
from apps.employees.serializers import EmployeeSerializer

class FollowupSerializer(serializers.ModelSerializer):
    assigned_to_detail = EmployeeSerializer(source='assigned_to', read_only=True)
    lead_name = serializers.CharField(source='lead.name', read_only=True, default='')
    customer_name = serializers.CharField(source='customer.company_name', read_only=True, default='')

    class Meta:
        model = Followup
        fields = '__all__'
