
import stripe

from decimal import Decimal

from django.conf import settings
from django.db import transaction
from django.core.exceptions import ValidationError

from apps.payments.models import Payment
from apps.orders.models import Order


stripe.api_key = settings.STRIPE_SECRET_KEY


@transaction.atomic
def create_payment(user, order_id):

    order = (
        Order.objects
        .select_for_update()
        .filter(
            id=order_id,
            user=user
        )
        .first()
    )

    if not order:
        raise ValidationError("Order not found.")

    if order.status != Order.Status.PENDING:
        raise ValidationError(
            "This order cannot be paid."
        )

    existing = Payment.objects.filter(
        order=order,
        status=Payment.Status.PENDING
    ).first()

    if existing:
        return existing

    if order.total <= Decimal("0.00"):
        raise ValidationError("Invalid payment amount.")

    amount = int(order.total * 100)

    intent = stripe.PaymentIntent.create(
        amount=amount,
        currency="usd",
        automatic_payment_methods={
            "enabled": True
        },
        metadata={
            "order_id": str(order.id),
            "user_id": str(user.id)
        },
        idempotency_key=f"order-{order.id}",
    )

    payment = Payment.objects.create(
        order=order,
        user=user,
        stripe_payment_intent_id=intent.id,
        amount=order.total,
        currency="usd",
        status=Payment.Status.PENDING
    )

    return payment, intent.client_secret
