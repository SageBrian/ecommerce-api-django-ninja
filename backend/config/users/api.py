from ninja import Router
from django.contrib.auth import authenticate
from django.contrib.auth.hashers import make_password
from typing import List
from .models import User, Address
from .schemas import (
    UserCreateSchema,
    UserSchema,
    UserUpdateSchema,
    AddressSchema,
    AddressCreateSchema,
)
from core.authentication import AuthBearer
from core.exceptions import APIException

router = Router()


@router.post("/register", response=UserSchema)
def register(request, payload: UserCreateSchema):
    if User.objects.filter(email=payload.email).exists():
        raise APIException("Email already registered")

    if User.objects.filter(username=payload.username).exists():
        raise APIException("Username already taken")

    user_data = payload.dict()
    user_data["password"] = make_password(payload.password)
    user = User.objects.create(**user_data)
    return user


@router.post("/login")
def login(request, email: str, password: str):
    user = authenticate(request, username=email, password=password)
    if user:
        # In production, implement JWT tokens here
        return {"message": "Login successful", "user_id": user.id}
    raise APIException("Invalid credentials", status_code=401)


@router.get("/profile", response=UserSchema, auth=AuthBearer())
def get_profile(request):
    return request.auth


@router.put("/profile", response=UserSchema, auth=AuthBearer())
def update_profile(request, payload: UserUpdateSchema):
    user = request.auth
    for attr, value in payload.dict(exclude_unset=True).items():
        setattr(user, attr, value)
    user.save()
    return user


@router.get("/addresses", response=List[AddressSchema], auth=AuthBearer())
def list_addresses(request):
    return Address.objects.filter(user=request.auth)


@router.post("/addresses", response=AddressSchema, auth=AuthBearer())
def create_address(request, payload: AddressCreateSchema):
    if payload.is_default:
        Address.objects.filter(user=request.auth).update(is_default=False)

    address = Address.objects.create(user=request.auth, **payload.dict())
    return address
