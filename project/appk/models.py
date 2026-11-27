from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator

class UserWithPhone(AbstractUser):
    phone = models.CharField(
        "Номер телефона",
        max_length=17,
        validators=[RegexValidator(r"^\+?[0-9]{10,15}$", "Введите корректный номер")]
    )
    full_name = models.CharField("ФИО", max_length=255, blank=True)
    birth_date = models.DateField("Дата рождения", null=True, blank=True)

    def __str__(self):
        return self.username

class Course(models.Model):
    name = models.CharField("Вид транспорта", max_length=100)
    image = models.ImageField("Фото", upload_to='courses/', blank=True, null=True) 
    
    def __str__(self): 
        return self.name

class Application(models.Model):
    STATUS_CHOICES = [
        ('Новая', 'Новая'),
        ('Идет обучение', 'Идет обучение'),
        ('Обучение завершено', 'Обучение завершено')
    ]
    
    user = models.ForeignKey(UserWithPhone, on_delete=models.CASCADE, verbose_name="Пользователь")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, verbose_name="Курс")
    start_date = models.DateField("Дата начала")
    payment = models.CharField("Способ оплаты", max_length=50)
    status = models.CharField("Статус", max_length=30, choices=STATUS_CHOICES, default='Новая')
    review = models.TextField("Отзыв", blank=True, null=True)
    
    def __str__(self): 
        return f"Заявка {self.id} - {self.user.username}"