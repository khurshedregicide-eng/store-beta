
import stripe

from django.conf import settings
from django.core.exceptions import ValidationError as DjangoValidationError

from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from apps.payments.models import Payment
from apps.payments.serializers import (
    CreatePaymentSerializer,
    PaymentSerializer,
)
from apps.payments.services import create_payment


class CreatePaymentView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = CreatePaymentSerializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        try:
            result = create_payment(
                user=request.user,
                order_id=serializer.validated_data["order_id"]
            )

            if isinstance(result, tuple):
                payment, client_secret = result
            else:
                payment = result
                client_secret = None

        except DjangoValidationError as error:
            return Response(
                {"detail": error.messages},
                status=status.HTTP_400_BAD_REQUEST
            )

        except stripe.StripeError:
            return Response(
                {"detail": "Payment provider error."},
                status=status.HTTP_502_BAD_GATEWAY
            )

        data = PaymentSerializer(payment).data
        data["client_secret"] = client_secret

        return Response(
            data,
            status=status.HTTP_201_CREATED
        )


class PaymentListView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        payments = Payment.objects.filter(
            user=request.user
        )

        serializer = PaymentSerializer(
            payments,
            many=True
        )

        return Response(serializer.data)
