from django import forms
from .models import UserForm, CustomUser
from django.contrib.auth.forms import UserCreationForm

class UserFormForm(forms.ModelForm):
    class Meta:
        model = UserForm
        fields = ['Username', 'Password']


class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ["username", "email", "phone_number", "password1", "password2"]
        
        
