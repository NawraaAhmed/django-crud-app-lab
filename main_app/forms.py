from .models import Perfume, Review
from django import forms

class PerfumeForm(forms.ModelForm):
    class Meta:
        model = Perfume
        fields = ['name', 'brand', 'price']


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']
