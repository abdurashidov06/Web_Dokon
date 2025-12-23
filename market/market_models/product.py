from django.db import models

from market.market_models.category import Category
from market.market_models.seller import Seller


class Product(models.Model):
    title=models.CharField(max_length=100)
    image=models.ImageField(upload_to='images/product_images/')
    description=models.TextField(blank=True)
    price=models.DecimalField(decimal_places=2, max_digits=10)
    quantity=models.PositiveIntegerField()
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    created_by=models.ForeignKey(Seller,on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)
