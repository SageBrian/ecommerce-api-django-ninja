from ninja import Router, Query
from django.shortcuts import get_object_or_404
from .models import Product, Category, Review
from .schemas import (
    ProductSchema,
    ProductCreateSchema,
    ProductUpdateSchema,
    CategorySchema,
    CategoryCreateSchema,
    ReviewCreateSchema,
    ReviewSchema,
)
from typing import List, Optional
from decimal import Decimal
from core.authentication import AuthBearer
from core.exceptions import APIException


router = Router()

# categories


@router.get("/categories", response=List[CategorySchema])
def list_categories(request):
    return Category.objects.filter(is_active=True)

@router.post("/categories", response=CategorySchema)
def create_category(request, payload: CategoryCreateSchema):
    category = Category.objects.create(**payload.dict())
    return category
# products


@router.get("/products", response=List[ProductSchema])
def list_products(
    request,
    category_id: Optional[int] = Query(None),
    search: Optional[str] = Query(None),
    min_price: Optional[Decimal] = Query(None),
    max_price: Optional[Decimal] = Query(None),
):
    products = Product.objects.filter(is_active=True)
    if category_id:
        products = products.filter(category_id=category_id)
    if search:
        products = products.filter(name__icontains=search)
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)
    return products


@router.get("/products/{slug}/", response=ProductSchema)
def get_product(request, slug: str):
    return get_object_or_404(Product, slug=slug, is_active=True)


@router.post("/products", response=ProductSchema)
def create_product(request, payload: ProductCreateSchema):
    product = Product.objects.create(**payload.dict())
    return product


@router.put("/products/{slug}/", response=ProductSchema)
def update_product(request, slug: str, payload: ProductUpdateSchema):
    product = get_object_or_404(Product, slug=slug)
    for attr, value in payload.dict(exclude_unset=True).items():
        setattr(product, attr, value)
    product.save()
    return product


@router.delete("/products/{slug}/", auth=AuthBearer())
def delete_product(request, slug: str):
    product = get_object_or_404(Product, slug=slug)
    product.is_active = False
    product.save()
    return {"message": "Product deleted successfully"}


# reviews


@router.post("/products/{slug}/reviews", response=ReviewSchema, auth=AuthBearer())
def create_review(request, slug: str, payload: ReviewCreateSchema):
    product = get_object_or_404(Product, slug=slug)

    review = Review.objects.create(product=product, **payload.dict())
    return review


@router.get("/products/{slug}/reviews", response=ReviewSchema, auth=AuthBearer())
def list_reviews(request, slug: str):
    return Review.objects.filter(slug=slug)
