from django import forms

from orders.order_models.order import Order


class OrderCreateForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = [
            'order_id',
            'user',
            'order_product',
            'total_price',
            'status',

        ]

