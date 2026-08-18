from rest_framework import serializers
from .models import Task
from apps.employees.serializers import EmployeeSerializer

class TaskSerializer(serializers.ModelSerializer):
    assigned_to_detail = EmployeeSerializer(source='assigned_to', read_only=True)
    created_by_detail = EmployeeSerializer(source='created_by', read_only=True)

    class Meta:
        model = Task
        fields = '__all__'
