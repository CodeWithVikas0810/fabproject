from django.contrib import admin
from .models import Post


# Register your models here.
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "created_at",
    )
    search_fields = (
        "user__username",
        "content",
    )
