
from django import forms
from .models import Product


class ProductForm(forms.ModelForm):

    class Meta:
        model = Product
        fields = [
            'name',
            'description',
            'price',
            'image',
            'category',
            'manufacturer',
            'tags',
        ]

    def clean_name(self):
        name = self.cleaned_data['name']

        if len(name.strip()) < 6:
            raise forms.ValidationError(
                'Название должно содержать минимум 6 символов.'
            )

        return name

    def clean_price(self):
        price = self.cleaned_data['price']

        if price <= 0:
            raise forms.ValidationError(
                'Цена должна быть больше 0.'
            )

        return price
