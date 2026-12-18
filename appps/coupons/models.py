
from django.db import models
from django.conf import settings
from django.core.validators import (
    MinValueValidator,
    MaxValueValidator,
)
from django.utils import timezone


class Coupon(models.Model):

    class DiscountType(models.TextChoices):
        PERCENTAGE = "percentage", "Percentage"
        FIXED = "fixed", "Fixed amount"

    code = models.CharField(
        max_length=50,
        unique=True,
        db_index=True
    )

    description = models.TextField(blank=True)

    discount_type = models.CharField(
        max_length=20,
        choices=DiscountType.choices
    )

    discount_value = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0.01)]
    )

    min_order_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    max_discount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True
    )

    usage_limit = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    usage_count = models.PositiveIntegerField(default=0)

    per_user_limit = models.PositiveIntegerField(default=1)

    start_date = models.DateTimeField()

    end_date = models.DateTimeField()

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.code

    def clean(self):
        from django.core.exceptions import ValidationError

        if self.discount_type == self.DiscountType.PERCENTAGE:
            if self.discount_value > 100:
                raise ValidationError(
                    {"discount_value": "Percentage cannot exceed 100."}
                )

        if self.end_date and self.start_date:
            if self.end_date <= self.start_date:
                raise ValidationError(
                    {"end_date": "End date must be after start date."}
                )

    def is_valid(self):
        now = timezone.now()

        if not self.is_active:
            return False

        if self.start_date > now or self.end_date < now:
            return False

        if (
            self.usage_limit is not None
            and self.usage_count >= self.usage_limit
        ):
            return False

        return True


class CouponUsage(models.Model):

    coupon = models.ForeignKey(
        Coupon,
        on_delete=models.PROTECT,
        related_name="usages"
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="coupon_usages"
    )

    order = models.OneToOneField(
        "orders.Order",
        on_delete=models.PROTECT,
        related_name="coupon_usage"
    )

    discount_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    used_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("coupon", "user")

    def __str__(self):
        return f"{self.user} - {self.coupon.code}"
