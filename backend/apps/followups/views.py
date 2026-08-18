from rest_framework import viewsets, permissions
from .models import Followup
from .serializers import FollowupSerializer

class FollowupViewSet(viewsets.ModelViewSet):
    queryset = Followup.objects.all().order_by('scheduled_time')
    serializer_class = FollowupSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = Followup.objects.all().order_by('scheduled_time')
        status_param = self.request.query_params.get('status')
        type_param = self.request.query_params.get('type')
        if status_param:
            queryset = queryset.filter(status=status_param)
        if type_param:
            queryset = queryset.filter(type=type_param)
        return queryset
