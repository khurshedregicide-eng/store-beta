
from django.urls import path

from apps.coupons.views import (
    ValidateCouponView,
    MyCouponHistoryView,
)

urlpatterns = [
    path(
        "validate/",
        ValidateCouponView.as_view(),
        name="coupon-validate"
    ),

    path(
        "history/",
        MyCouponHistoryView.as_view(),
        name="coupon-history"
    ),
]
