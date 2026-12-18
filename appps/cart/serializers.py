
from rest_framework import serializers

from .models import Cart, CartItem
from apps.products.models import Product


class CartItemSerializer(serializers.ModelSerializer):

    product_name = serializers.CharField(
        source="product.name",
        read_only=True
    )

    product_slug = serializers.CharField(
        source="product.slug",
        read_only=True
    )

    product_price = serializers.DecimalField(
        source="product.final_price",
        max_digits=12,
        decimal_places=2,
        read_only=True
    )

    total_price = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        read_only=True
    )

    class Meta:
        model = CartItem
        fields = [
            "id",
            "product",
            "product_name",
            "product_slug",
            "product_price",
            "quantity",
            "total_price",
        ]

        read_only_fields = [
            "id",
            "product_name",
            "product_slug",
            "product_price",
            "total_price",
        ]

    def validate_product(self, product):

        if product.status != Product.Status.ACTIVE:
            raise serializers.ValidationError(
                "This product is unavailable"
            )

        if product.stock < 1:
            raise serializers.ValidationError(
                "Product is out of stock"
            )

        return product

    def validate_quantity(self, quantity):

        if quantity < 1:
            raise serializers.ValidationError(
                "Quantity must be at least 1"
            )

        return quantity

    def validate(self, attrs):

        product = attrs.get(
            "product",
            getattr(self.instance, "product", None)
        )

        quantity = attrs.get(
            "quantity",
            getattr(self.instance, "quantity", 1)
        )

        if product and quantity > product.stock:
            raise serializers.ValidationError({
                "quantity": "Not enough stock available"
            })

        return attrs


class CartSerializer(serializers.ModelSerializer):

    items = CartItemSerializer(many=True, read_only=True)

    total_items = serializers.IntegerField(read_only=True)

    total_price = serializers.DecimalField(
        max_digits=14,
        decimal_places=2,
        read_only=True
    )

    class Meta:
        model = Cart
        fields = [
            "id",
            "items",
            "total_items",
            "total_price",
            "created_at",
            "updated_at",
        ]
