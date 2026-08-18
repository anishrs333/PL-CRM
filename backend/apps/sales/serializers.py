from rest_framework import serializers
from .models import Opportunity
from apps.customers.serializers import CustomerSerializer
from apps.employees.serializers import EmployeeSerializer

class OpportunitySerializer(serializers.ModelSerializer):
    customer_detail = CustomerSerializer(source='customer', read_only=True)
    assigned_to_detail = EmployeeSerializer(source='assigned_to', read_only=True)

    class Meta:
        model = Opportunity
        fields = '__all__'
