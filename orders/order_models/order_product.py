from django.db import models

from market.market_models.product import Product
from orders.order_models.order import Order


class OrderProduct(models.Model):

    STATUS_CHOICES = [
        ('new', 'New'),
        ('paid', 'Paid'),
        ('canceled', 'Canceled'),
    ]
    order=models.ForeignKey(Order,on_delete=models.CASCADE)
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity=models.PositiveIntegerField()
    price=models.DecimalField(decimal_places=2,max_digits=10)

    def __str__(self):
        return self.quantity * self.price
