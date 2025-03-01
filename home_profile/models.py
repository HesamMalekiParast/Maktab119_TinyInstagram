from django.db import models
from accounts.models import CustomUser
from src import mixins as core_mixins

class Profile(core_mixins.Timestamps):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    bio = models.TextField()
    profile_pic = models.ImageField(upload_to="profile_pic", null=True, blank=True)
    is_private = models.BooleanField(default=False)


class Follow(models.Model):
    follower_id = models.ForeignKey(CustomUser, on_delete=models.CASCADE,related_name='following')
    following_id = models.ForeignKey(CustomUser, on_delete=models.CASCADE,related_name='follower')
    status = models.BooleanField(default=False)
