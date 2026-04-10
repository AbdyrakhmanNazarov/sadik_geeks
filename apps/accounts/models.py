from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField
from django.core.validators import RegexValidator
from .managers import UserManager


kg_phone_validator = RegexValidator(
    regex=r'^\+996\d{9}$',
    message="Введите номер в формате: +996700123456"
)


class User(AbstractUser):
    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"
        ordering = ("-date_joined",)

    ROLE_CHOICES = [
        ('user', 'Пользователь'),
        ('admin', 'Администратор'),
    ]

    email = models.EmailField(unique=True, verbose_name="Электронная почта")

    username = models.CharField(
        unique=True,
        verbose_name="Имя",
        max_length=150
    )

    phone_number = PhoneNumberField(
        region="KG",
        unique=True,
        verbose_name="Номер телефона",
        validators=[kg_phone_validator],
        help_text="+996700123456"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    age = models.IntegerField(default=0, verbose_name="Возраст")
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='user')

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    def __str__(self):
        return self.email

    @property
    def is_admin(self):
        return self.role == "admin"