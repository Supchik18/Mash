from django.contrib import admin
from django.urls import path, include
from .views import *

urlpatterns = [
    path('', home, name='home'),
    path('catalog/', catalog, name='catalog'),
    path('contact/', contact, name='contact'),
    path('product/<int:pk>/', product, name='product'),
    path('part/<int:pk>/', part_detail, name='part_detail'),
    path('cart/', cart_view, name='cart'),
    path('manager/', manager_home, name=('manager')),
    path('add-to-cart/', add_to_cart, name='add_to_cart'),
    path('update-cart/', update_cart, name='update_cart'),
    path('login/', login_view, name=('login')),
    path('register/', register_view, name=('register')),
    path('logout/', logout_view, name='logout'),
    path('orders/', order_history, name='order_history'),
    path('checkout/', checkout, name='checkout'),
    path('prometheus/', include('django_prometheus.urls'))
]