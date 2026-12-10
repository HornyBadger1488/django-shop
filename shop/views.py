
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator

from .models import Product
from shop.forms import ProductForm


def home(request):
    query = request.GET.get('q', '')
    category = request.GET.get('category', '')

    products = Product.objects.filter(status='published')

    if query:
        products = (
            products.filter(name__icontains=query)
            | products.filter(description__icontains=query)
        )

    if category:
        products = products.filter(category=category)

    paginator = Paginator(products, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'shop/home.html', {
        'products': page_obj,
        'page_obj': page_obj,
        'query': query,
        'selected_category': category,
        'categories': Product.CATEGORY_CHOICES,
    })


@login_required(login_url='login')
def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)

        if form.is_valid():
            product = form.save(commit=False)
            product.owner = request.user
            product.save()
            return redirect('home')
    else:
        form = ProductForm()

    return render(request, 'shop/add_product.html', {
        'form': form
    })


@login_required(login_url='login')
def edit_product(request, product_id):
    product = get_object_or_404(
        Product,
        id=product_id,
        owner=request.user
    )

    if request.method == 'POST':
        form = ProductForm(
            request.POST,
            request.FILES,
            instance=product
        )

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ProductForm(instance=product)

    return render(request, 'shop/edit_product.html', {
        'form': form,
        'product': product
    })


@login_required(login_url='login')
def delete_product(request, product_id):
    product = get_object_or_404(
        Product,
        id=product_id,
        owner=request.user
    )

    if request.method == 'POST':
        product.delete()
        return redirect('home')

    return render(request, 'shop/delete_product.html', {
        'product': product
    })
