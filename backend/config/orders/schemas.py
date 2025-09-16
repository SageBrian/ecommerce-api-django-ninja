from ninja import ModelSchema, Schema
from .models import Order, OrderItem, Cart, CartItem
from typing import List
from decimal import Decimal


class CartItemSchema(ModelSchema):
    product_name: str
    product_price: Decimal
    total_price: Decimal

    class Config:
        model = CartItem
        model_fields = ["id", "product_id", "quantity", "created_at"]

    @staticmethod
    def resolve_product_name(obj):
        return obj.product.name

    @staticmethod
    def resolve_product_price(obj):
        return obj.product.price

    @staticmethod
    def resolve_total_price(obj):
        return obj.quantity * obj.product.price


class CartSchema(ModelSchema):
    items: List[CartItemSchema]
    total_amount: Decimal

    class Config:
        model = Cart
        model_fields = ["id", "created_at", "updated_at"]

    @staticmethod
    def resolve_total_amount(obj):
        return sum(item.quantity * item.product.price for item in obj.items.all())


class AddToCartSchema(Schema):
    product_id: int
    quantity: int = 1


class OrderItemSchema(ModelSchema):
    product_name: str

    class Config:
        model = OrderItem
        model_fields = ["id", "product_id", "quantity", "price"]

    @staticmethod
    def resolve_product_name(obj):
        return obj.product.name


class OrderSchema(ModelSchema):
    items: List[OrderItemSchema]

    class Config:
        model = Order
        model_fields = "__all__"


class CreateOrderSchema(Schema):
    shipping_address: str
