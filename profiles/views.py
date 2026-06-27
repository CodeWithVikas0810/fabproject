from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import EditProfileForm


# Create your views here.
@login_required
def profile(request):
    """User Profile"""
    profile = request.user.profile
    return render(request, "profiles/profile.html", {"profile": profile})


@login_required
def edit(request):
    """User can edit profile by using this function"""

    profile = request.user.profile
    if request.method == "POST":
        form = EditProfileForm(request.POST, request.FILES, instance=profile)

        if form.is_valid():

            form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect("profiles:profile")

    else:
        form = EditProfileForm(instance=profile)

    return render(request, "profiles/edit.html", {"form": form})
