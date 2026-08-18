from rest_framework import serializers
from .models import Quotation, QuotationItem
from apps.customers.serializers import CustomerSerializer
from apps.products.serializers import ProductSerializer

class QuotationItemSerializer(serializers.ModelSerializer):
    product_detail = ProductSerializer(source='product', read_only=True)

    class Meta:
        model = QuotationItem
        fields = '__all__'

class QuotationSerializer(serializers.ModelSerializer):
    items = QuotationItemSerializer(many=True, read_only=True)
    customer_detail = CustomerSerializer(source='customer', read_only=True)

    class Meta:
        model = Quotation
        fields = '__all__'
