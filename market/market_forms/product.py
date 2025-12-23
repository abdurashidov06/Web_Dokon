from django import forms
from django.template.context_processors import request

from market.market_models.product import Product


class ProductCreateForm(forms.ModelForm):
    class Meta:
        model = Product
        fields=[
            'title',
            'image',
            'description',
            'price',
            'quantity',
            'category',
            'created_by',
        ]

    def clean(self):
        cleaned_data = super().clean()
        quantity = self.cleaned_data.get('quantity')
        price = self.cleaned_data.get('price')
        if quantity <= 0 or price <= 0:
            raise forms.ValidationError("Tovarni soni va narxi 0 dan baland bo'lishi kerak")
        return cleaned_data

    def save(self, commit=True, user=None):
        product = super().save(commit=False)
        if user:
            product.created_by = user
        if commit:
            product.save()
        return product