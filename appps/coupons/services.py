
from decimal import Decimal, ROUND_HALF_UP

from django.db import transaction
from django.core.exceptions import ValidationError

from apps.coupons.models import Coupon, CouponUsage


def calculate_discount(coupon, order_amount):

    order_amount = Decimal(str(order_amount))

    if coupon.discount_type == Coupon.DiscountType.PERCENTAGE:

        discount = (
            order_amount *
            coupon.discount_value /
            Decimal("100")
        )

    else:
        discount = coupon.discount_value

    if coupon.max_discount is not None:
        discount = min(discount, coupon.max_discount)

    discount = min(discount, order_amount)

    return discount.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )


@transaction.atomic
def validate_coupon(code, user, order_amount):

    coupon = (
        Coupon.objects
        .select_for_update()
        .filter(code=code.strip().upper())
        .first()
    )

    if not coupon:
        raise ValidationError("Coupon not found.")

    if not coupon.is_valid():
        raise ValidationError("Coupon is expired or inactive.")

    if CouponUsage.objects.filter(
        coupon=coupon,
        user=user
    ).count() >= coupon.per_user_limit:
        raise ValidationError(
            "You have reached the usage limit."
        )

    order_amount = Decimal(str(order_amount))

    if order_amount < coupon.min_order_amount:
        raise ValidationError(
            "Minimum order amount not reached."
        )

    discount = calculate_discount(
        coupon,
        order_amount
    )

    return {
        "coupon": coupon,
        "discount": discount,
        "final_amount": order_amount - discount,
    }
