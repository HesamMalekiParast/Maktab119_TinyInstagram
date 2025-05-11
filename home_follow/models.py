from django.db import models
from accounts.models import CustomUser


class Follow(models.Model):
    follower = models.ForeignKey(CustomUser, on_delete=models.CASCADE,related_name='following')
    following = models.ForeignKey(CustomUser, on_delete=models.CASCADE,related_name='follower')
    created_at = models.DateTimeField(auto_now_add=True)


    class Meta:
        unique_together = ('follower', 'following')