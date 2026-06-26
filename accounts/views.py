from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render, redirect
import traceback

from .forms import SignupForm, LoginForm
from .services import UserService

# Create your views here.


def signup_view(request):
    """Creating a signup page"""

    if request.method == "POST":
        form = SignupForm(request.POST)

        if form.is_valid():
            UserService.create_user(form)

            messages.success(request, "Account Created Successfully")

            return redirect("accounts:login")
    else:
        form = SignupForm()

    return render(request, "accounts/signup.html", {"form": form})

    # def login_view(request):
    """Creating login page"""

    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():

            user = UserService.authenticate_user(
                form.cleaned_data["username"], form.cleaned_data["password"]
            )

            if user:
                login(request, user)
                messages.success(request, "Welcome back!")
                return redirect("profiles:profile")

            messages.error(request, "Invalid username or password")

    else:
        form = LoginForm()

    return render(
        request,
        "accounts/login.html",
        {"form": form},
    )


def login_view(request):
    if request.method == "POST":
        print("Reached login POST")

        form = LoginForm(request.POST)

        print("Form created")

        if form.is_valid():
            print("Form valid")

            # user = UserService.authenticate_user(
            #     form.cleaned_data["username"],
            #     form.cleaned_data["password"],
            # )

            # print("Authenticated:", user)
            try:
                print("Before authenticate")
                user = UserService.authenticate_user(
                    form.cleaned_data["password"],
                    form.cleaned_data["username"],
                )
                print("Authenticated:", user)
            except Exception as e:
                import traceback

                print(traceback.format_exc())
                raise

            if user:
                print("Calling login()")
                login(request, user)
                print("Login successful")

                return redirect("profiles:profile")

            print("Authentication failed")

    else:
        form = LoginForm()

    return render(request, "accounts/login.html", {"form": form})


@login_required
def logout_view(request):
    """Creating the logout page"""
    logout(request)
    return redirect("accounts:login")
