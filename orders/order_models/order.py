from django.db import models

from market.market_models.seller import Seller
from orders.order_models.order_product import OrderProduct


class Order(models.Model):
    order_id = models.AutoField(primary_key=True)
    user=models.ForeignKey(Seller,on_delete=models.CASCADE)
    STATUS_CHOICES = [
        ('new', 'New'),
        ('paid', 'Paid'),
        ('canceled', 'Canceled'),
    ]
    order_product=models.ForeignKey(OrderProduct,on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'Order #{self.order_id}'
