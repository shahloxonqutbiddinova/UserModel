from django.db import models

from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.contrib.auth.base_user import BaseUserManager


class UserManager(BaseUserManager):
    def create_user(self, username, password = None, **kwargs):
        if not username:
            raise Exception("Username bo'lishi shart")

        kwargs.setdefault('is_active', True)
        kwargs.setdefault('is_superuser', False)
        kwargs.setdefault('is_staff', False)

        user = self.model(
            username=username,
            **kwargs
        )
        user.set_password(password)
        user.save(using= self._db)
        return user

    def create_superuser(self, username, password = None, **kwargs):
        kwargs.setdefault('is_active', True)
        kwargs.setdefault('is_staff', True)
        kwargs.setdefault('is_superuser', True)

        return self.create_user(username, password, **kwargs)


class User(AbstractBaseUser,PermissionsMixin):
    username = models.CharField(max_length=100, unique=True)
    phone = models.CharField(max_length=50, unique=True)
    fullname = models.CharField(max_length=150)
    email = models.EmailField()

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = UserManager()

    REQUIRED_FIELDS = ['phone']
    USERNAME_FIELD = 'username'

    def __str__(self):
        return self.username




