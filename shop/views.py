from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .forms import ProductForm


def home(request):
    products = Product.objects.all()

    return render(request, 'shop/home.html', {
        'products': products
    })


def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ProductForm()

    return render(request, 'shop/add_product.html', {
        'form': form
    })


def edit_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ProductForm(instance=product)

    return render(request, 'shop/edit_product.html', {
        'form': form,
        'product': product
    })


def delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':
        product.delete()
        return redirect('home')

    return render(request, 'shop/delete_product.html', {
        'product': product
    })