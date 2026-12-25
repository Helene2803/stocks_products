from rest_framework import serializers
from .models import Product, Stock, StockProduct
from rest_framework.relations import PrimaryKeyRelatedField


class ProductSerializer(serializers.ModelSerializer):

    class Meta:
        model = Product
        fields = ['title', 'description']


class ProductPositionSerializer(serializers.ModelSerializer):

    product = PrimaryKeyRelatedField(queryset = Product.objects.all())

    class Meta:
        model = StockProduct
        fields = ['product', 'quantity', 'price']


class StockSerializer(serializers.ModelSerializer):
    positions = ProductPositionSerializer(many=True)

    class Meta:
        model = Stock
        fields = ['address', 'positions']

    def create(self, validated_data):

        positions = validated_data.pop('positions')

        stock = super().create(validated_data)

        for pos in positions:
            StockProduct.objects.create(stock=stock, **pos)

        return stock

    def update(self, instance, validated_data):

        positions = validated_data.pop('positions')

        stock = super().update(instance, validated_data)

        for pos in positions:
            product = pos.pop('product')
            StockProduct.objects.update_or_create(stock=stock, product=product, defaults=pos)

        return stock
