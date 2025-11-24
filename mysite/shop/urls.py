from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    path('', views.home, name='home'),
    path('products/', views.products_list, name='products'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('cart/', views.CartView.as_view(), name='cart'),
]