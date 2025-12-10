from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.


NULLABLE = {'null': True, 'blank': True}


class User(AbstractUser):
    username = models.CharField(max_length=45, verbose_name='Имя пользователя')
    email = models.EmailField(unique=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        return f'User_object_{self.username}_{self.pk}'
