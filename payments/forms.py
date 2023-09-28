from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth.forms import UsernameField
from django.utils.translation import gettext_lazy as _

class LoginForm(AuthenticationForm):
    username = UsernameField(widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Username' , "autofocus": True}))
    password = forms.CharField(label=_("Password"), strip=False,widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'}))