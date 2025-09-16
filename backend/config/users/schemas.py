from ninja import ModelSchema, Schema
from .models import User, Address
from typing import Optional
from datetime import datetime


class UserCreateSchema(Schema):
    username: str
    email: str
    password: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone: Optional[str] = None


class UserSchema(ModelSchema):
    class Config:
        model = User
        model_fields = [
            "id",
            "username",
            "email",
            "first_name",
            "last_name",
            "phone",
            "is_verified",
            "created_at",
        ]


class UserUpdateSchema(Schema):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone: Optional[str] = None


class AddressSchema(ModelSchema):
    class Config:
        model = Address
        model_fields = "__all__"


class AddressCreateSchema(Schema):
    title: str
    address_line_1: str
    address_line_2: Optional[str] = ""
    city: str
    state: str
    postal_code: str
    country: str
    is_default: bool = False
