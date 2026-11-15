from django import forms
from django.utils.translation import gettext_lazy as _

PRODUCT_QUANTITY_CHOICES=[(i,str(i)) for i in range(1,21)]

class CartAddProductForm(forms.Form):
    quantity=forms.TypedChoiceField(label=_('Quantity'),coerce=int,choices=PRODUCT_QUANTITY_CHOICES)
    override=forms.BooleanField(widget=forms.HiddenInput,required=False,initial=False)