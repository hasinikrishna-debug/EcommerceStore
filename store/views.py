from django.shortcuts import render, redirect
from .models import Product

cart = []

def home(request):
    products = Product.objects.all()
    return render(request, 'home.html', {'products': products})

def product_detail(request, product_id):
    product = Product.objects.get(id=product_id)
    return render(request, 'product_detail.html', {'product': product})

def add_to_cart(request, product_id):
    product = Product.objects.get(id=product_id)
    cart.append(product)
    return redirect('/cart/')

def view_cart(request):
    return render(request, 'cart.html', {'cart_items': cart}) 
def place_order(request):
    cart.clear()
    return render(request, 'order.html')