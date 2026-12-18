
from django.urls import path

from apps.payments.views import (
    CreatePaymentView,
    PaymentListView,
)

from apps.payments.webhooks import StripeWebhookView


urlpatterns = [
    path(
        "create/",
        CreatePaymentView.as_view(),
        name="payment-create"
    ),

    path(
        "",
        PaymentListView.as_view(),
        name="payment-list"
    ),

    path(
        "webhook/",
        StripeWebhookView.as_view(),
        name="stripe-webhook"
    ),
]
