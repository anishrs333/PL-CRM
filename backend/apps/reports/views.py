from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions
from django.db.models import Sum, Count
from apps.leads.models import Lead, LeadStatus
from apps.customers.models import Customer
from apps.sales.models import Opportunity, DealStage
from apps.tasks.models import Task, TaskStatus
from apps.followups.models import Followup, FollowupStatus
from apps.leads.serializers import LeadSerializer

class DashboardSummaryView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        total_leads = Lead.objects.count()
        converted_leads = Lead.objects.filter(is_converted=True).count()
        conversion_rate = round((converted_leads / total_leads * 100), 1) if total_leads > 0 else 0.0

        total_customers = Customer.objects.count()

        total_opps = Opportunity.objects.count()
        pipeline_sum = Opportunity.objects.exclude(stage__in=[DealStage.CLOSED_LOST, DealStage.CLOSED_WON]).aggregate(Sum('amount'))['amount__sum'] or 0.00
        won_revenue = Opportunity.objects.filter(stage=DealStage.CLOSED_WON).aggregate(Sum('amount'))['amount__sum'] or 0.00

        pending_tasks = Task.objects.filter(status__in=[TaskStatus.PENDING, TaskStatus.IN_PROGRESS]).count()
        pending_followups = Followup.objects.filter(status=FollowupStatus.PENDING).count()

        # Breakdown by lead status
        leads_by_status_qs = Lead.objects.values('status').annotate(count=Count('id'))
        leads_by_status = {item['status']: item['count'] for item in leads_by_status_qs}

        # Breakdown by deal stage
        deals_by_stage_qs = Opportunity.objects.values('stage').annotate(count=Count('id'), total_amount=Sum('amount'))
        deals_by_stage = {item['stage']: {'count': item['count'], 'amount': float(item['total_amount'] or 0)} for item in deals_by_stage_qs}

        # Recent 5 leads
        recent_leads = Lead.objects.order_by('-created_at')[:5]
        recent_leads_serialized = LeadSerializer(recent_leads, many=True).data

        return Response({
            'kpis': {
                'total_leads': total_leads,
                'converted_leads': converted_leads,
                'conversion_rate': conversion_rate,
                'total_customers': total_customers,
                'total_opportunities': total_opps,
                'pipeline_value': float(pipeline_sum),
                'won_revenue': float(won_revenue),
                'pending_tasks': pending_tasks,
                'pending_followups': pending_followups,
            },
            'leads_by_status': leads_by_status,
            'deals_by_stage': deals_by_stage,
            'recent_leads': recent_leads_serialized
        })
