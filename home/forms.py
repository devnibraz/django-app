from django import forms
from .models import UserForm

class UserFormForm(forms.ModelForm):
    class Meta:
        model = UserForm
        fields = ['Username', 'Password']
