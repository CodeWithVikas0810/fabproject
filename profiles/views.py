from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import EditProfileForm
from .models import Profile


# Create your views here.
@login_required
def profile(request):
    """User Profile"""
    profile, _ = Profile.objects.get_or_create(user=request.user)
    return render(request, "profiles/profile.html", {"profile": profile})


@login_required
def edit(request):
    """User can edit profile by using this function"""

    profile, _ = Profile.objects.get_or_create(user=request.user)
    if request.method == "POST":
        form = EditProfileForm(request.POST, request.FILES, instance=profile)

        if form.is_valid():

            form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect("profiles:profile")

    else:
        form = EditProfileForm(instance=profile)

    return render(request, "profiles/edit.html", {"form": form})
