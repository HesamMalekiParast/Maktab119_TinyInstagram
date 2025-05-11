from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from .managers import CustomUserManager
from src import mixins as core_mixins


class CustomUser(AbstractBaseUser, PermissionsMixin, core_mixins.Timestamps):
    email = models.EmailField(max_length=255, unique=True)
    username = models.CharField(max_length=255, unique=True)
    is_verified = models.BooleanField(default=False)
    otp = models.CharField(max_length=6, blank=True, null=True)
    forgot_password_token = models.CharField(max_length=6, blank=True, null=True)
    full_name = models.CharField(max_length=255, blank=False, null=False)
    bio = models.TextField(default=None,null=True, blank=True)
    profile_pic = models.ImageField(upload_to="profile_pic/",default='profile_pic/default.png', null=True, blank=True)
    is_private = models.BooleanField(default=False)

    is_active = models.BooleanField(default=True)
    is_superuser = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username','full_name']

    class Meta:
        verbose_name_plural = 'کاربران'

    def __str__(self):
        return self.email


class AdminUser(CustomUser):
    class Meta:
        proxy = True
        verbose_name_plural = 'کاربران ادمین'


class ClientUser(CustomUser):
    class Meta:
        proxy = True
        verbose_name_plural = 'کاربران معمولی'
