
from django.contrib import admin

from .models import Category, Product, ProductImage


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = [
        "name",
        "parent",
        "is_active",
        "created_at",
    ]

    list_filter = ["is_active"]
    search_fields = ["name"]
    prepopulated_fields = {"slug": ("name",)}


class ProductImageInline(admin.TabularInline):

    model = ProductImage
    extra = 1


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = [
        "name",
        "sku",
        "category",
        "price",
        "discount_price",
        "stock",
        "status",
        "created_at",
    ]

    list_filter = [
        "status",
        "category",
        "is_featured",
    ]

    search_fields = [
        "name",
        "sku",
    ]

    prepopulated_fields = {"slug": ("name",)}

    inlines = [ProductImageInline]


@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):

    list_display = [
        "product",
        "is_primary",
        "created_at",
    ]
