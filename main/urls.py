from django.urls import path

from main.views import index, shop, checkout, cart, contact

app_name = "main"

urlpatterns = [
    path("", index, name="index"),
    path("shop/", shop, name="shop"),
    path("checkout/", checkout, name="checkout"),
    path("cart/", cart, name="cart"),
    path("contact/", contact, name="contact"),
]
