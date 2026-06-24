from django.forms import ModelForm

from .models import Profile


class EditProfileForm(ModelForm):
    """Using this you can update your profile info"""

    class Meta:
        """Change profile table"""

        model = Profile
        fields = ["bio", "profile_picture", "cover_picture"]
