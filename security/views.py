from django.contrib import auth
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import redirect, render

from core.utils import is_manager_or_editor

from .forms import RegistrationForm


# Create your views here.
def register(request):

    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = RegistrationForm()

    context = {"form": form}
    return render(request, "register.html", context)


def login(request):

    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = AuthenticationForm(request, request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]
            user = auth.authenticate(username=username, password=password)
            if user is not None:
                auth.login(request, user)

            if is_manager_or_editor:
                return redirect("dashboard")
            return redirect("home")
    else:
        form = AuthenticationForm()
    context = {"form": form}
    return render(request, "login.html", context)
