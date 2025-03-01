from django.db import models
from src import mixins as core_mixins
from accounts.models import CustomUser

class Posts(core_mixins.Timestamps):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    caption = models.TextField()
    image_url = models.URLField()

class Comments(core_mixins.Timestamps):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    post = models.ForeignKey(Posts, on_delete=models.CASCADE)
    comment = models.TextField()


class Likes(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    post = models.ForeignKey(Posts, on_delete=models.CASCADE)


    # user and post should be (unique together) because one user can do multiple like for one post