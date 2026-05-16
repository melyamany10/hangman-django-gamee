from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import CustomUser


class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(label="Email address")

    class Meta:
        model = CustomUser
        fields = ("email", "first_name", "last_name")


class EmailAuthenticationForm(AuthenticationForm):
    username = forms.EmailField(label="Email address")
