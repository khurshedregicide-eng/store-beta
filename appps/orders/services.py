
from decimal import Decimal

from django.db import transaction
from django.core.exceptions import ValidationError

from apps.cart.models import Cart, CartItem
from apps.orders.models import Order, OrderItem


@transaction.atomic
def create_order(
    user,
    shipping_address,
    phone,
    notes=""
):
    cart = (
        Cart.objects
        .select_for_update()
        .filter(user=user)
        .first()
    )

    if not cart:
        raise ValidationError("Cart not found.")

    cart_items = list(
        CartItem.objects
        .select_related("product")
        .filter(cart=cart)
    )

    if not cart_items:
        raise ValidationError("Your cart is empty.")

    subtotal = Decimal("0.00")

    prepared_items = []

    for item in cart_items:
        product = item.product

        if not product.is_active:
            raise ValidationError(
                f"{product.name} is unavailable."
            )

        if item.quantity <= 0:
            raise ValidationError(
                "Invalid product quantity."
            )

        price = product.price

        item_total = price * item.quantity

        subtotal += item_total

        prepared_items.append({
            "product": product,
            "name": product.name,
            "price": price,
            "quantity": item.quantity,
            "total": item_total,
        })

    shipping_cost = Decimal("0.00")

    order = Order.objects.create(
        user=user,
        subtotal=subtotal,
        shipping_cost=shipping_cost,
        total=subtotal + shipping_cost,
        shipping_address=shipping_address,
        phone=phone,
        notes=notes,
    )

    OrderItem.objects.bulk_create([
        OrderItem(
            order=order,
            product=item["product"],
            product_name=item["name"],
            price=item["price"],
            quantity=item["quantity"],
            total=item["total"],
        )
        for item in prepared_items
    ])

    cart_items_query = CartItem.objects.filter(cart=cart)
    cart_items_query.delete()

    return order
