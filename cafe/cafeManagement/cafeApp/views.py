from rest_framework import viewsets

from .models import Category, MenuItem, Order
from .serializers import (
    CategorySerializer,
    MenuItemSerializer,
    OrderSerializer,
)
from rest_framework import status as http_status
from rest_framework.decorators import action
from rest_framework.response import Response


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class MenuItemViewSet(viewsets.ModelViewSet):
    serializer_class = MenuItemSerializer

    def get_queryset(self):
        queryset = MenuItem.objects.select_related("category")

        category = self.request.query_params.get("category")
        available = self.request.query_params.get("available")
        max_price = self.request.query_params.get("max_price")

        if category:
            queryset = queryset.filter(category_id=category)
        if available:
            queryset = queryset.filter(is_available=(available.lower() == "true"))
        if max_price:
            queryset = queryset.filter(price__lte=max_price)

        return queryset

class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    http_method_names = ["get", "post", "head", "options"]

    TRANSITIONS = {
        "PENDING": ["PREPARING", "CANCELLED"],
        "PREPARING": ["SERVED", "CANCELLED"],
        "SERVED": [],
        "CANCELLED": [],
    }

    def get_queryset(self):
        queryset = Order.objects.prefetch_related("items__menu_item")

        status = self.request.query_params.get("status")
        table = self.request.query_params.get("table")
        customer = self.request.query_params.get("customer")

        if status:
            queryset = queryset.filter(status=status.upper())
        if table:
            queryset = queryset.filter(table_number=table)
        if customer:
            queryset = queryset.filter(customer_name__icontains=customer)

        return queryset

    @action(detail=True, methods=["post"], url_path="status")
    def set_status(self, request, pk=None):
        order = self.get_object()
        new_status = str(request.data.get("status", "")).upper()

        if new_status not in self.TRANSITIONS[order.status]:
            return Response(
                {"detail": f"Cannot change from {order.status} to {new_status or 'nothing'}."},
                status=http_status.HTTP_400_BAD_REQUEST,
            )

        order.status = new_status
        order.save(update_fields=["status"])
        return Response(self.get_serializer(order).data)