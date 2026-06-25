from django.db import models
from django.conf import settings


# Create your models here.
class Post(models.Model):
    """Creating Post"""

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="posts"
    )
    post_picture = models.ImageField(upload_to="posts_pictures/", blank=True, null=True)
    content = models.TextField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - {self.content[:30]}"
