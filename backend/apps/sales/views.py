from rest_framework import viewsets, permissions
from .models import Opportunity
from .serializers import OpportunitySerializer

class OpportunityViewSet(viewsets.ModelViewSet):
    queryset = Opportunity.objects.all().order_by('-created_at')
    serializer_class = OpportunitySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = Opportunity.objects.all().order_by('-created_at')
        stage = self.request.query_params.get('stage')
        search = self.request.query_params.get('search')
        if stage:
            queryset = queryset.filter(stage=stage)
        if search:
            queryset = queryset.filter(title__icontains=search)
        return queryset
