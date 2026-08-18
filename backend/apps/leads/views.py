from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from .models import Lead, LeadStatus
from .serializers import LeadSerializer
from apps.customers.models import Customer, CustomerStatus

class LeadViewSet(viewsets.ModelViewSet):
    queryset = Lead.objects.all().order_by('-created_at')
    serializer_class = LeadSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        queryset = Lead.objects.all().order_by('-created_at')
        
        # Filter by status / search query
        status_param = self.request.query_params.get('status')
        source_param = self.request.query_params.get('source')
        search = self.request.query_params.get('search')
        
        if status_param:
            queryset = queryset.filter(status=status_param)
        if source_param:
            queryset = queryset.filter(source=source_param)
        if search:
            queryset = queryset.filter(name__icontains=search) | queryset.filter(company__icontains=search)

        # Non-admin sales employees see their assigned leads or unassigned ones
        if hasattr(user, 'role') and user.role == 'SALES_EMPLOYEE':
            queryset = queryset.filter(assigned_to=user) | queryset.filter(assigned_to__isnull=True)
            
        return queryset

    @action(detail=True, methods=['post'])
    def convert(self, request, pk=None):
        """Convert a lead to a Customer account."""
        lead = self.get_object()
        if lead.is_converted:
            return Response({'error': 'Lead is already converted.'}, status=status.HTTP_400_BAD_REQUEST)
        
        customer = Customer.objects.create(
            company_name=lead.company or lead.name,
            contact_person=lead.name,
            email=lead.email or '',
            phone=lead.phone or '',
            status=CustomerStatus.ACTIVE,
            notes=f"Converted from Lead #{lead.id}. Original notes: {lead.notes or ''}"
        )
        
        lead.is_converted = True
        lead.status = LeadStatus.CONVERTED
        lead.converted_at = timezone.now()
        lead.save()
        
        return Response({
            'message': 'Lead successfully converted to Customer.',
            'customer_id': customer.id
        })
