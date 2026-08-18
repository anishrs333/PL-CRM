from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Quotation, QuotationItem
from .serializers import QuotationSerializer, QuotationItemSerializer
from .pdf import generate_quotation_pdf

class QuotationViewSet(viewsets.ModelViewSet):
    queryset = Quotation.objects.all().order_by('-created_at')
    serializer_class = QuotationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    @action(detail=True, methods=['get'])
    def pdf(self, request, pk=None):
        """Generate and download PDF for the quotation."""
        quotation = self.get_object()
        quotation.calculate_totals()
        return generate_quotation_pdf(quotation)

class QuotationItemViewSet(viewsets.ModelViewSet):
    queryset = QuotationItem.objects.all()
    serializer_class = QuotationItemSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        item = serializer.save()
        item.quotation.calculate_totals()

    def perform_update(self, serializer):
        item = serializer.save()
        item.quotation.calculate_totals()

    def perform_destroy(self, instance):
        quotation = instance.quotation
        instance.delete()
        quotation.calculate_totals()
