from rest_framework import viewsets, permissions
from .models import Customer
from .serializers import CustomerSerializer

class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all().order_by('-created_at')
    serializer_class = CustomerSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = Customer.objects.all().order_by('-created_at')
        search = self.request.query_params.get('search')
        status_param = self.request.query_params.get('status')
        if search:
            queryset = queryset.filter(company_name__icontains=search) | queryset.filter(contact_person__icontains=search)
        if status_param:
            queryset = queryset.filter(status=status_param)
        return queryset
