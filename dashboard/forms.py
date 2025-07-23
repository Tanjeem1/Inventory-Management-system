from django import forms
from .models import Product, Order
import re

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = '__all__'

class OrderForm(forms.ModelForm):
    order_quantity = forms.IntegerField(min_value=1)

    class Meta:
        model = Order
        fields = ['name', 'order_quantity']

    def clean_order_quantity(self):
        order_quantity = self.cleaned_data['order_quantity']
        if order_quantity <= 0:
            raise forms.ValidationError("Order quantity must be greater than zero.")
        return order_quantity

    def clean(self):
        cleaned_data = super().clean()
        product = cleaned_data.get('name')
        order_quantity = cleaned_data.get('order_quantity')
        if product and order_quantity is not None:
            quantity_str = product.quantity or '0'
            numeric_quantity = re.search(r'\d+', quantity_str)
            max_quantity = int(numeric_quantity.group(0)) if numeric_quantity else 0
            if order_quantity > max_quantity:
                cleaned_data['order_quantity'] = max_quantity
                self.add_error('order_quantity', f"Order quantity adjusted to available stock: {max_quantity}.")
        return cleaned_data