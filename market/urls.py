from django.urls import path

from market.market_views.product import get_products, create_category, create_product

urlpatterns=[
    path('products/',get_products,name='product_list'),
    path('products/create/',create_category,name='create_category'),
    path('categories/create/',create_product,name='create_product'),

]