
from django.db import transaction
from django.db.models import F

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Cart, CartItem
from .serializers import CartSerializer, CartItemSerializer
from apps.products.models import Product
from rest_framework import serializers

class CartView(APIView):

    permission_classes = [IsAuthenticated]

    def get_cart(self):
        cart, created = Cart.objects.get_or_create(
            user=self.request.user
        )
        return cart

    def get(self, request):
        cart = self.get_cart()

        serializer = CartSerializer(cart)

        return Response(serializer.data)


class AddToCartView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = CartItemSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        product = serializer.validated_data["product"]
        quantity = serializer.validated_data["quantity"]

        with transaction.atomic():

            cart, _ = Cart.objects.get_or_create(
                user=request.user
            )

            item, created = CartItem.objects.get_or_create(
                cart=cart,
                product=product,
                defaults={"quantity": quantity}
            )

            if not created:
                item.quantity = F("quantity") + quantity
                item.save(update_fields=["quantity"])
                item.refresh_from_db()

            if item.quantity > product.stock:
                raise serializers.ValidationError(
                    "Not enough stock available"
                )

        return Response(
            CartSerializer(cart).data,
            status=status.HTTP_201_CREATED
        )


class UpdateCartItemView(APIView):

    permission_classes = [IsAuthenticated]

    def patch(self, request, item_id):

        try:
            item = CartItem.objects.get(
                id=item_id,
                cart__user=request.user
            )
        except CartItem.DoesNotExist:
            return Response(
                {"detail": "Cart item not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = CartItemSerializer(
            item,
            data=request.data,
            partial=True
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(CartItemSerializer(item).data)


class RemoveCartItemView(APIView):

    permission_classes = [IsAuthenticated]

    def delete(self, request, item_id):

        deleted, _ = CartItem.objects.filter(
            id=item_id,
            cart__user=request.user
        ).delete()

        if not deleted:
            return Response(
                {"detail": "Cart item not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(
            {"detail": "Product removed from cart"},
            status=status.HTTP_200_OK
        )


class ClearCartView(APIView):

    permission_classes = [IsAuthenticated]

    def delete(self, request):

        CartItem.objects.filter(
            cart__user=request.user
        ).delete()

        return Response(
            {"detail": "Cart cleared successfully"},
            status=status.HTTP_200_OK
        )
