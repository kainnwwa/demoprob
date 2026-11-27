from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError
from .models import UserWithPhone

class UserWithPhoneCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = UserWithPhone
        fields = ("username", "full_name", "birth_date", "phone", "email")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if 'password1' in self.fields: self.fields['password1'].help_text = None
        if 'username' in self.fields: self.fields['username'].help_text = None

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if len(username) < 6:
            raise ValidationError("Логин должен содержать минимум 6 символов.")
        if not username.isalnum():
            raise ValidationError("Логин должен состоять только из латинских букв и цифр.")
        return username

    def clean_password2(self):
        password1 = self.cleaned_data.get("password1")
        password2 = self.cleaned_data.get("password2")
        if password1 and password2 and password1 != password2:
            raise ValidationError("Пароли не совпадают.")
        if len(password2) < 8:
            raise ValidationError("Пароль должен содержать минимум 8 символов.")
        return password2