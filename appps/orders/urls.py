
from django.urls import path

from apps.orders.views import (
    OrderListView,
    OrderDetailView,
    CreateOrderView,
    CancelOrderView,
)

urlpatterns = [
    path(
        "",
        OrderListView.as_view(),
        name="order-list"
    ),

    path(
        "create/",
        CreateOrderView.as_view(),
        name="order-create"
    ),

    path(
        "<uuid:id>/",
        OrderDetailView.as_view(),
        name="order-detail"
    ),

    path(
        "<uuid:id>/cancel/",
        CancelOrderView.as_view(),
        name="order-cancel"
    ),
]
