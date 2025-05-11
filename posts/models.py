from django.db import models
from src import mixins as core_mixins
from accounts.models import CustomUser


class Posts(core_mixins.Timestamps):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='posts')
    caption = models.TextField(null=True, blank=True)
    image_field = models.ImageField(upload_to='posts/', null=False, blank=False)

class Comments(core_mixins.Timestamps):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    post = models.ForeignKey(Posts, on_delete=models.CASCADE, related_name='comments')
    comment = models.TextField()


class Likes(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    post = models.ForeignKey(Posts, on_delete=models.CASCADE, related_name='likes')

    class Meta:
        unique_together = ['user', 'post']