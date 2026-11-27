from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.core.validators import MinLengthValidator
from .models import UserWithPhone

class UserWithPhoneCreationForm(UserCreationForm):
    username = forms.CharField(
        validators=[MinLengthValidator(6, "Логин должен быть минимум 6 символов")],
        help_text="Латиница и цифры, минимум 6 символов"
    )
    
    class Meta(UserCreationForm.Meta):
        model = UserWithPhone
        fields = ("username", "full_name", "birth_date", "phone", "email")
        
    def clean_password2(self):
        password2 = super().clean_password2()
        if password2 and len(password2) < 8:
            raise forms.ValidationError("Пароль должен быть минимум 8 символов ")
        return password2