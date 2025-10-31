from django import forms
from .models import linkup
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class linkform(forms.ModelForm):
    class Meta:
        model = linkup
        fields = ['text', 'photo']

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField()
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')