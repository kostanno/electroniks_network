from rest_framework import serializers
from .models import NetworkNode, Product


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"


class NetworkNodeSerializer(serializers.ModelSerializer):
    products = ProductSerializer(many=True, read_only=True)

    class Meta:
        model = NetworkNode
        fields = "__all__"
        read_only_fields = ("created_at",)

    def update(self, instance, validated_data):
        validated_data.pop("debt", None)
        return super().update(instance, validated_data)
