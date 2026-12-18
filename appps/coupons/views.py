
from django.core.exceptions import ValidationError as DjangoValidationError

from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status, generics

from apps.coupons.models import CouponUsage
from apps.coupons.serializers import (
    ValidateCouponSerializer,
    CouponUsageSerializer,
)
from apps.coupons.services import validate_coupon


class ValidateCouponView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = ValidateCouponSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            result = validate_coupon(
                code=serializer.validated_data["code"],
                user=request.user,
                order_amount=serializer.validated_data["order_amount"],
            )

        except DjangoValidationError as error:
            return Response(
                {"detail": error.messages},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response({
            "valid": True,
            "coupon": result["coupon"].code,
            "discount": result["discount"],
            "final_amount": result["final_amount"],
        })


class MyCouponHistoryView(generics.ListAPIView):

    permission_classes = [IsAuthenticated]

    serializer_class = CouponUsageSerializer

    def get_queryset(self):
        return (
            CouponUsage.objects
            .filter(user=self.request.user)
            .select_related("coupon")
        )
