from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path(
        'add-to-cart/<int:product_id>/',
        views.add_to_cart,
        name='add_to_cart'
    ),

    path('cart/', views.cart, name='cart'),

    path(
        'remove/<int:cart_id>/',
        views.remove_from_cart,
        name='remove'
    ),

    path(
        'product/<int:id>/',
        views.product_detail,
        name='product_detail'
    ),

    path(
        'place-order/',
        views.place_order,
        name='place_order'
    ),

    path(
        'order-success/',
        views.order_success,
        name='order_success'
    ),
    path('products/', views.products, name='products'),
]