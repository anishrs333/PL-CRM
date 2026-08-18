from rest_framework import serializers
from .models import Lead
from apps.employees.serializers import EmployeeSerializer

class LeadSerializer(serializers.ModelSerializer):
    assigned_to_detail = EmployeeSerializer(source='assigned_to', read_only=True)

    class Meta:
        model = Lead
        fields = '__all__'
