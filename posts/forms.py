from django import forms
from .models import Post


class PostForm(forms.ModelForm):
    """Form for creating post"""

    class Meta:
        model = Post
        fields = ["content", "post_picture"]

        widgets = {
            "content": forms.Textarea(
                attrs={"rows": 3, "placeholder": "What's on your mind?"}
            )
        }

    def clean(self):
        cleaned_data = super().clean()
        content = cleaned_data.get("content", "").strip()
        image = cleaned_data.get("post_picture")
        if not content and not image:
            raise forms.ValidationError("Add text or an image.")
        return cleaned_data
