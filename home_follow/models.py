from django.db import models
from accounts.models import CustomUser


class Follow(models.Model):
    follower_id = models.ForeignKey(CustomUser, on_delete=models.CASCADE,related_name='following')
    following_id = models.ForeignKey(CustomUser, on_delete=models.CASCADE,related_name='follower')
    status = models.BooleanField(default=False)
