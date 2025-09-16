from django.contrib import admin
from django.urls import path
from ninja import NinjaAPI
from products.api import router as products_router
from users.api import router as users_router


# from users.api import router as user_router

api = NinjaAPI(
    title="API",
    version="1.0.0",
    description="ecommerce_API",
)

api.add_router("/users/", users_router)
api.add_router("/products/", products_router)



urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", api.urls),
]



