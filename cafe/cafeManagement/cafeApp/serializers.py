from django.db import transaction
from rest_framework import serializers
from .models import Category, MenuItem, Order, OrderItem


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name"]


class MenuItemSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True)

    class Meta:
        model = MenuItem
        fields = ["id", "name", "category", "category_name", "price", "is_available"]

class OrderItemSerializer(serializers.ModelSerializer):
    menu_item_name = serializers.CharField(source="menu_item.name", read_only=True)

    class Meta:
        model = OrderItem
        fields = ["id", "menu_item", "menu_item_name", "quantity", "unit_price"]
        read_only_fields = ["unit_price"]
        extra_kwargs = {"quantity": {"min_value": 1}}

    def validate_menu_item(self, menu_item):
        if not menu_item.is_available:
            raise serializers.ValidationError(f"{menu_item.name} is not available.")
        return menu_item


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)
    total = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = ["id", "customer_name", "table_number", "status",
                  "created_at", "items", "total"]
        read_only_fields = ["status"]

    def get_total(self, order):
        return sum(item.quantity * item.unit_price for item in order.items.all())

    def validate_items(self, items):
        if not items:
            raise serializers.ValidationError("An order needs at least one item.")

        ids = [item["menu_item"].id for item in items]
        if len(ids) != len(set(ids)):
            raise serializers.ValidationError("Each item can appear only once. Increase the quantity instead.")
        return items

    @transaction.atomic
    def create(self, validated_data):
        items_data = validated_data.pop("items")
        order = Order.objects.create(**validated_data)

        for item in items_data:
            OrderItem.objects.create(
                order=order,
                menu_item=item["menu_item"],
                quantity=item["quantity"],
                unit_price=item["menu_item"].price,
            )
        return order