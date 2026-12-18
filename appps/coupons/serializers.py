
from rest_framework import serializers

from apps.coupons.models import Coupon, CouponUsage


class CouponSerializer(serializers.ModelSerializer):

    class Meta:
        model = Coupon
        fields = [
            "id",
            "code",
            "description",
            "discount_type",
            "discount_value",
            "min_order_amount",
            "max_discount",
            "start_date",
            "end_date",
            "is_active",
        ]

        read_only_fields = ["id"]


class ValidateCouponSerializer(serializers.Serializer):

    code = serializers.CharField(max_length=50)

    order_amount = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        min_value=0.01
    )


class CouponUsageSerializer(serializers.ModelSerializer):

    coupon_code = serializers.CharField(
        source="coupon.code",
        read_only=True
    )

    class Meta:
        model = CouponUsage
        fields = [
            "id",
            "coupon_code",
            "discount_amount",
            "used_at",
        ]

        read_only_fields = fields
