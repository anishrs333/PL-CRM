from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from apps.employees.models import Employee, EmployeeRole
from apps.products.models import Product, ProductCategory
from apps.leads.models import Lead, LeadSource, LeadStatus, LeadPriority
from apps.customers.models import Customer, CustomerStatus
from apps.sales.models import Opportunity, DealStage
from apps.followups.models import Followup, FollowupType, FollowupStatus
from apps.tasks.models import Task, TaskPriority, TaskStatus
from apps.quotations.models import Quotation, QuotationItem, QuotationStatus

class Command(BaseCommand):
    help = 'Seeds initial sample data for CRM demonstration.'

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE('Seeding CRM sample data...'))

        # 1. Seed Admin User
        admin, created = Employee.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@crm.local',
                'first_name': 'System',
                'last_name': 'Administrator',
                'role': EmployeeRole.ADMIN,
                'is_staff': True,
                'is_superuser': True,
                'department': 'Executive Management',
                'designation': 'Chief Administrator'
            }
        )
        if created:
            admin.set_password('admin123')
            admin.save()
            self.stdout.write(self.style.SUCCESS('Created Superuser Admin (username: admin, password: admin123)'))

        # 2. Seed Sales Employee User
        sales_user, created = Employee.objects.get_or_create(
            username='sales_alex',
            defaults={
                'email': 'alex@crm.local',
                'first_name': 'Alex',
                'last_name': 'Morgan',
                'role': EmployeeRole.SALES_EMPLOYEE,
                'department': 'Regional Sales',
                'designation': 'Senior Sales Executive'
            }
        )
        if created:
            sales_user.set_password('sales123')
            sales_user.save()
            self.stdout.write(self.style.SUCCESS('Created Sales Employee (username: sales_alex, password: sales123)'))

        # 3. Seed Products
        p1, _ = Product.objects.get_or_create(
            sku='CRM-ENT-001',
            defaults={
                'name': 'Enterprise CRM SaaS License (Annual)',
                'category': ProductCategory.SUBSCRIPTION,
                'unit_price': 1200.00,
                'tax_percentage': 18.00,
                'description': 'Full access to all CRM modules for up to 50 active users.'
            }
        )

        p2, _ = Product.objects.get_or_create(
            sku='CRM-IMP-002',
            defaults={
                'name': 'Custom Onboarding & ERP Integration',
                'category': ProductCategory.CONSULTING,
                'unit_price': 3500.00,
                'tax_percentage': 18.00,
                'description': 'Dedicated implementation engineer for database migration and API configuration.'
            }
        )

        # 4. Seed Leads
        l1, _ = Lead.objects.get_or_create(
            email='john@acmecorp.com',
            defaults={
                'name': 'John Doe',
                'company': 'Acme Corporation',
                'phone': '+91 98765 43210',
                'source': LeadSource.WEBSITE,
                'status': LeadStatus.QUALIFIED,
                'priority': LeadPriority.HIGH,
                'assigned_to': sales_user,
                'expected_value': 4700.00,
                'notes': 'Interested in cloud deployment and custom quotation features.'
            }
        )

        l2, _ = Lead.objects.get_or_create(
            email='sarah@techglobal.io',
            defaults={
                'name': 'Sarah Jenkins',
                'company': 'TechGlobal Solutions',
                'phone': '+1 555 019 2831',
                'source': LeadSource.REFERRAL,
                'status': LeadStatus.NEW,
                'priority': LeadPriority.MEDIUM,
                'assigned_to': sales_user,
                'expected_value': 8500.00,
                'notes': 'Looking for multi-currency pipeline tracking.'
            }
        )

        # 5. Seed Customers
        c1, _ = Customer.objects.get_or_create(
            email='contact@innovatelabs.com',
            defaults={
                'company_name': 'Innovate Labs Pvt Ltd',
                'contact_person': 'Robert Chen',
                'phone': '+91 80 4123 9900',
                'address': '7th Block, Koramangala',
                'city': 'Bengaluru',
                'country': 'India',
                'industry': 'Software & AI',
                'status': CustomerStatus.ACTIVE
            }
        )

        # 6. Seed Opportunity
        opp1, _ = Opportunity.objects.get_or_create(
            title='Innovate Labs 50-Seat Expansion',
            defaults={
                'customer': c1,
                'stage': DealStage.NEGOTIATION,
                'amount': 14200.00,
                'probability': 80,
                'expected_close_date': timezone.now().date() + timedelta(days=15),
                'assigned_to': sales_user,
                'notes': 'Final price negotiation in progress.'
            }
        )

        # 7. Seed Quotation
        q1, q1_created = Quotation.objects.get_or_create(
            quote_number='QT-2026-001',
            defaults={
                'customer': c1,
                'opportunity': opp1,
                'valid_until': timezone.now().date() + timedelta(days=30),
                'status': QuotationStatus.SENT,
                'notes': 'Thank you for choosing CRM Enterprise!',
                'created_by': admin
            }
        )
        if q1_created:
            QuotationItem.objects.create(
                quotation=q1,
                product=p1,
                description=p1.name,
                quantity=10,
                unit_price=p1.unit_price,
                tax_percentage=p1.tax_percentage
            )
            QuotationItem.objects.create(
                quotation=q1,
                product=p2,
                description=p2.name,
                quantity=1,
                unit_price=p2.unit_price,
                tax_percentage=p2.tax_percentage
            )
            q1.calculate_totals()

        # 8. Seed Tasks & Followups
        Task.objects.get_or_create(
            title='Send revised quotation to Acme Corp',
            defaults={
                'assigned_to': sales_user,
                'created_by': admin,
                'due_date': timezone.now() + timedelta(days=2),
                'priority': TaskPriority.HIGH,
                'status': TaskStatus.PENDING,
                'lead': l1
            }
        )

        Followup.objects.get_or_create(
            title='Contract review call with Robert Chen',
            defaults={
                'type': FollowupType.CALL,
                'customer': c1,
                'opportunity': opp1,
                'scheduled_time': timezone.now() + timedelta(days=1),
                'status': FollowupStatus.PENDING,
                'assigned_to': sales_user,
                'notes': 'Confirm delivery schedule.'
            }
        )

        self.stdout.write(self.style.SUCCESS('Successfully seeded sample CRM dataset!'))
