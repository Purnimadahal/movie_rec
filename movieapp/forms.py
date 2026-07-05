from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Genre, Industry

class SignUpForm(UserCreationForm):
    email = forms.EmailField(max_length=254, required=True, widget=forms.EmailInput(attrs={'class': 'form-control'}))
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')
    
    def __init__(self, *args, **kwargs):
        super(SignUpForm, self).__init__(*args, **kwargs)
        for field_name in ['username', 'password1', 'password2']:
            self.fields[field_name].widget.attrs['class'] = 'form-control'

class IndustrySelectionForm(forms.Form):
    industry = forms.ModelChoiceField(
        queryset=Industry.objects.all(),
        empty_label="Select Bollywood or Hollywood",
        widget=forms.Select(attrs={'class': 'form-control', 'style': 'font-size: 1.1rem; padding: 10px;'})
    )

class GenreSelectionForm(forms.Form):
    genre = forms.ModelChoiceField(
        queryset=Genre.objects.all(),
        empty_label="Select a genre",
        widget=forms.Select(attrs={'class': 'form-control', 'style': 'font-size: 1.1rem; padding: 10px;'})
    )