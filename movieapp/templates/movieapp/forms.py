from django import forms
from .models import Industry

class IndustrySelectionForm(forms.Form):
    industry = forms.ModelChoiceField(
        queryset=Industry.objects.all(),
        empty_label="Select Bollywood or Hollywood",
        widget=forms.Select(attrs={'class': 'form-control'})
    )