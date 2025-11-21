from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Product, Category
from .forms import ProductForm


def product_list(view):
    """Display all products"""
    products = Product.objects.all().select_related('category')
    return render(view, 'products/product_list.html', {'products': products})


def add_product(request):
    """Add a new product"""
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product added successfully!')
            return redirect('product_list')
    else:
        form = ProductForm()
    
    return render(request, 'products/add_product.html', {'form': form})


def product_detail(request, pk):
    """Display detailed information about a single product"""
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'products/product_detail.html', {'product': product})
