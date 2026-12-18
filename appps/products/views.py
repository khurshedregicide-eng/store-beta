
from rest_framework import viewsets, filters
from rest_framework.permissions import AllowAny

from django_filters.rest_framework import DjangoFilterBackend

from .models import Category, Product
from .serializers import (
    CategorySerializer,
    ProductSerializer,
    ProductCreateSerializer,
)
from .permissions import IsAdminOrReadOnly
from .filters import ProductFilter


class CategoryViewSet(viewsets.ModelViewSet):

    queryset = Category.objects.filter(is_active=True)
    serializer_class = CategorySerializer

    permission_classes = [IsAdminOrReadOnly]

    lookup_field = "slug"


class ProductViewSet(viewsets.ModelViewSet):

    permission_classes = [IsAdminOrReadOnly]

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    filterset_class = ProductFilter

    search_fields = [
        "name",
        "description",
        "sku",
    ]

    ordering_fields = [
        "price",
        "created_at",
        "name",
    ]

    ordering = ["-created_at"]

    lookup_field = "slug"

    def get_queryset(self):
        queryset = Product.objects.select_related(
            "category"
        ).prefetch_related(
            "images"
        )

        if self.request.user.is_authenticated:
            if self.request.user.role == "ADMIN":
                return queryset

        return queryset.filter(status=Product.Status.ACTIVE)

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return ProductCreateSerializer

        return ProductSerializer
