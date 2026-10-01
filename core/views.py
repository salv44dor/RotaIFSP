from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password
from django.views.decorators.http import require_POST
from .models import *


# Create your views here.

def root(request):
    if not request.user.is_authenticated:
        return redirect(login_view)
    return redirect(painel)

def register_view(request):
    #User = get_user_model()

    #name = request.POST.get("name")
    #email = request.POST.get("email")
    #cpf = request.POST.get("cpf")
    #curso = request.POST.get("curso")
    #turma = request.POST.get("turma")


    #user = User.objects.create(
    #    name=name,
    #    email=email,
    #    first_name=name.split(' ')[0],
    #   password=make_password(),
    #)

    return render(request, 'user/register.html')

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("user")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect(painel)

    return render(request, "user/login.html")

@login_required
def logout_view(request):
    logout(request)
    return redirect(root)

@login_required
def painel(request):
    return render(request, "panels/base.html")
