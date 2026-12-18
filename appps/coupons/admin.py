
from django.contrib import admin

from apps.coupons.models import Coupon, CouponUsage


@admin.register(Coupon)
class CouponAdmin(admin.ModelAdmin):

    list_display = (
        "code",
        "discount_type",
        "discount_value",
        "usage_count",
        "usage_limit",
        "is_active",
        "start_date",
        "end_date",
    )

    list_filter = (
        "is_active",
        "discount_type",
    )

    search_fields = ("code",)

    readonly_fields = (
        "usage_count",
        "created_at",
    )


@admin.register(CouponUsage)
class CouponUsageAdmin(admin.ModelAdmin):

    list_display = (
        "coupon",
        "user",
        "order",
        "discount_amount",
        "used_at",
    )

    readonly_fields = (
        "coupon",
        "user",
        "order",
        "discount_amount",
        "used_at",
    )
