from rest_framework import serializers
from .models import Product,Category

class CategorySer(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields="__all__"


class ProductSerializer(serializers.ModelSerializer):
    final_price = serializers.ReadOnlyField()
    category = CategorySer(read_only=True) 
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(), source='category', write_only=True
    )

    class Meta:
        model = Product
        fields = '__all__'