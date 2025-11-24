from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Product, Cart
from django.contrib.auth import get_user_model

User = get_user_model()

def home(request):
    return render(request, 'shop/home.html')

def products_list(request):
    products = Product.objects.all()
    return render(request, 'shop/products.html', {'products': products})

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, 'shop/product_detail.html', {'product': product})

class CartView(LoginRequiredMixin, View):
    login_url = '/admin/login/'
    def get(self, request):
        cart, created = Cart.objects.get_or_create(user=request.user)
        products = cart.products.all()
        return render(request, 'shop/cart.html', {'cart': cart, 'products': products})