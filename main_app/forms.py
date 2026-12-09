from .models import Perfume
from django import forms

class PerfumeForm(forms.ModelForm):
    class Meta:
        model = Perfume
        fields = ['name', 'brand', 'price']