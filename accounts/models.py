from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from .managers import CustomUserManager
from src import mixins as core_mixins


class CustomUser(AbstractBaseUser, PermissionsMixin, core_mixins.Timestamps):
    email = models.EmailField(max_length=255, unique=True)
    username = models.CharField(max_length=255, unique=True)
    full_name = models.CharField(max_length=255, blank=False, null=False)
    bio = models.TextField(default=None,null=True, blank=True)
    profile_pic = models.ImageField(upload_to="profile_pic",default=None, null=True, blank=True)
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

    def get_profile_url(self):
        return 'managers/restaurants/'


class ClientUser(CustomUser):
    class Meta:
        proxy = True
        verbose_name_plural = 'کاربران معمولی'

    def get_profile_url(self):
        return 'clients/profile/'  # Example URL