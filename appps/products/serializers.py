
from rest_framework import serializers

from .models import Category, Product, ProductImage


class CategorySerializer(serializers.ModelSerializer):

    children = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = [
            "id",
            "name",
            "slug",
            "description",
            "image",
            "parent",
            "children",
            "is_active",
            "created_at",
        ]
        read_only_fields = ["id", "slug", "created_at"]

    def get_children(self, obj):
        children = obj.children.filter(is_active=True)
        return CategorySerializer(children, many=True).data


class ProductImageSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProductImage
        fields = [
            "id",
            "image",
            "alt_text",
            "is_primary",
        ]
        read_only_fields = ["id"]


class ProductSerializer(serializers.ModelSerializer):

    category_name = serializers.CharField(
        source="category.name",
        read_only=True
    )

    images = ProductImageSerializer(many=True, read_only=True)

    final_price = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        read_only=True
    )

    is_in_stock = serializers.BooleanField(read_only=True)

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "slug",
            "sku",
            "description",
            "category",
            "category_name",
            "price",
            "discount_price",
            "final_price",
            "stock",
            "is_in_stock",
            "status",
            "is_featured",
            "images",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "slug",
            "sku",
            "created_at",
            "updated_at",
        ]


class ProductCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Product
        fields = [
            "name",
            "description",
            "category",
            "price",
            "discount_price",
            "stock",
            "status",
            "is_featured",
        ]

    def validate(self, attrs):
        price = attrs.get("price")
        discount = attrs.get("discount_price")

        if discount is not None:
            if discount >= price:
                raise serializers.ValidationError({
                    "discount_price": "Discount must be lower than price"
                })

        return attrs
