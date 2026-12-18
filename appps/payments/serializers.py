
from rest_framework import serializers


class CreatePaymentSerializer(serializers.Serializer):

    order_id = serializers.UUIDField()


class PaymentSerializer(serializers.ModelSerializer):

    class Meta:
        from apps.payments.models import Payment

        model = Payment

        fields = [
            "id",
            "order",
            "amount",
            "currency",
            "status",
            "created_at",
        ]

        read_only_fields = fields
