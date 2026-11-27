from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import UserWithPhone

class UserWithPhoneCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = UserWithPhone
        fields = ("username", "full_name", "birth_date", "phone", "email")