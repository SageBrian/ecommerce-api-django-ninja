from ninja import ModelSchema, Schema
from .models import Product, Category, Review
from typing import Optional, List
from decimal import Decimal
from datetime import datetime


class CategorySchema(ModelSchema):
    
    class Config:
        model = Category
        model_fields = ["id", "name", "description", "is_active", "created_at", "updated_at"]
    

class CategoryCreateSchema(Schema):
    name: str
    description: Optional[str] = ""
    

class ProductSchema(ModelSchema):
     Category: CategorySchema | None = None

     class Config:
        model = Product
        model_fields = ["id", "name", "slug", "description", "price", "category", "stock_quantity", "is_active", "image", "created_at", "updated_at"]


class ProductCreateSchema(Schema):
    name: str
    description: str
    price: Decimal
    category_id: int
    stock_quantity: int = 0


class ProductUpdateSchema(Schema):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[Decimal] = None
    category_id: Optional[int] = None
    stock_quantity: Optional[int] = None


class ReviewSchema(ModelSchema):
    user_name: str

    class Config:
        model = Review
        model_fields = ["id", "rating", "comment", "created_at"]

    @staticmethod
    def resolve_user_name(obj):
        return obj.user.get_full_name() or obj.user.username


class ReviewCreateSchema(Schema):
    rating: int
    comment: Optional[str] = ""
