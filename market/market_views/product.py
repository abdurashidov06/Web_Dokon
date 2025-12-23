from django.shortcuts import render, redirect

from market.market_forms.category import CategoryForm
from market.market_forms.product import ProductCreateForm
from market.market_models.category import Category
from market.market_models.product import Product


def create_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('category_list')
    else:
        form = CategoryForm()
    return render(request, 'market/create_category.html', {'form': form})


def create_product(request):
    if request.method == 'POST':
        form = ProductCreateForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductCreateForm()
    return render(request, 'market/create_product.html', {'form': form})


def get_products(request):
    products = Product.objects.all()
    return render(request, 'market/product_list.html', {'products': products})

