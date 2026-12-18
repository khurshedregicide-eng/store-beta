
import stripe

from django.conf import settings
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.db import transaction
from django.utils.decorators import method_decorator

from rest_framework.views import APIView

from apps.payments.models import Payment
from apps.orders.models import Order


@method_decorator(csrf_exempt, name="dispatch")
class StripeWebhookView(APIView):

    authentication_classes = []
    permission_classes = []

    def post(self, request):

        payload = request.body

        signature = request.META.get(
            "HTTP_STRIPE_SIGNATURE", ""
        )

        try:
            event = stripe.Webhook.construct_event(
                payload,
                signature,
                settings.STRIPE_WEBHOOK_SECRET
            )

        except (ValueError, stripe.SignatureVerificationError):
            return HttpResponse(status=400)

        event_type = event["type"]
        intent = event["data"]["object"]

        if event_type in [
            "payment_intent.succeeded",
            "payment_intent.payment_failed",
            "payment_intent.canceled",
        ]:

            self.process_payment(event_type, intent)

        return HttpResponse(status=200)

    @transaction.atomic
    def process_payment(self, event_type, intent):

        payment = (
            Payment.objects
            .select_for_update()
            .filter(
                stripe_payment_intent_id=intent["id"]
            )
            .first()
        )

        if not payment:
            return

        if event_type == "payment_intent.succeeded":

            if payment.status != Payment.Status.PENDING:
                return

            # Проверяем фактическую сумму и валюту.
            expected_amount = int(payment.amount * 100)

            if (
                intent["amount_received"] != expected_amount
                or intent["currency"].lower() != payment.currency
            ):
                return

            payment.status = Payment.Status.SUCCEEDED
            payment.save(update_fields=["status", "updated_at"])

            order = payment.order

            if order.status == Order.Status.PENDING:
                order.status = Order.Status.CONFIRMED
                order.save(update_fields=["status", "updated_at"])

        elif event_type == "payment_intent.payment_failed":

            if payment.status == Payment.Status.PENDING:
                payment.status = Payment.Status.FAILED
                payment.save(update_fields=["status", "updated_at"])

        elif event_type == "payment_intent.canceled":

            if payment.status == Payment.Status.PENDING:
                payment.status = Payment.Status.CANCELLED
                payment.save(update_fields=["status", "updated_at"])
