from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render, redirect

from .forms import SignupForm, LoginForm
from .services import UserService

# Create your views here.


def signup_view(request):
    """Creating a signup page"""

    if request.method == "POST":
        form = SignupForm(request.POST)

        if (
            form.is_valid()
        ):  

            UserService.create_user(form)
            return redirect("accounts:login")
    else:
        form = SignupForm()

    return render(request, "accounts/signup.html", {"form": form})


def login_view(request):
    """Creating login page"""

    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():

            user = UserService.authenticate_user(
                form.cleaned_data["username"], form.cleaned_data["password"]
            )

            if user:
                login(
                    request, user
                )  
                return redirect("accounts:profile")

            messages.error(request, "Invalid username or password")
            return redirect("accounts:login")

    else:
        form = LoginForm()

    return render(
        request,
        "accounts/login.html",
        {"form": form},
    )


@login_required
def profile_view(request):
    """Redirect to profile view dummy till now"""
    return HttpResponse(f"Welcome {request.user.username}")


def logout_view(request):
    """Creating the logout page"""
    logout(request)
    return redirect("accounts:login")
