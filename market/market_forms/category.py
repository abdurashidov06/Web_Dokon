from django import forms

from market.market_models.category import Category


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['category_name', 'slug']

    def save(self, commit=True):
        category = super().save(commit=False)
        if not category.slug:
            category.slug = category.category_name.lower().replace(' ', '-')
        if commit:
            category.save()
        return category
