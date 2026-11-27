from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth import get_user_model
from django.core.validators import RegexValidator, MinLengthValidator

class UserWithPhone(AbstractUser):
    phone = models.CharField(
        "Номер телефона",
        max_length=17,
        validators=[RegexValidator(r"^\+?[0-9]{10,15}$", "Введите корректный номер")]
    )
    
    full_name = models.CharField("ФИО", max_length=255, blank=True)
    birth_date = models.DateField("Дата рождения", null=True, blank=True)

User = get_user_model()


class Course(models.Model):
    name = models.CharField(max_length=100) 
    def __str__(self):
        return self.name


class Application(models.Model):
    STATUS_CHOICES = [
        ('Новая', 'Новая'), 
        ('Идет обучение', 'Идет обучение'), 
        ('Обучение завершено', 'Обучение завершено')
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, verbose_name="Курс")
    start_date = models.DateField("Дата старта", null=True) 
    payment_method = models.CharField("Способ оплаты", max_length=50, default="Карта")
    
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='Новая', verbose_name="Статус")
    review_text = models.TextField("Отзыв", blank=True, null=True) # Сюда пишем отзыв
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    def __str__(self):
        return f"Заявка {self.id} - {self.user.username}"