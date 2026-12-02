from django.shortcuts import render, redirect, get_object_or_404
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
    return redirect(painel_root)

def register_root_view(requset):
    return redirect(register1_view)

def register1_view(request):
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

    return render(request, 'user/register_1.html')

def register2_view(request):
    return render(request, 'user/register_2.html')

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("user")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect(painel_root)

    return render(request, "user/login.html")

@login_required
def logout_view(request):
    logout(request)
    return redirect(root)

@login_required
def painel_root(request):
    if request.user:
        return redirect(crud)

@login_required
def painel_aluno(request):

    context = {
            'tipo_usuario': 'ALUNO'
        }

    return render(request, "panels/aluno/inicio.html", context)

@login_required
def painel_avisos_aluno(request):
    avisos = Aviso.objects.all()

    context = {
        'tipo_usuario': 'ALUNO',
        'avisos': avisos
    }

    return render(request, "panels/aluno/aviso.html", context)

@login_required
def painel_motorista(request):
    context = {
        'tipo_usuario': 'MOTORISTA'
    }

    return render(request, "panels/motorista/inicio.html", context)

@login_required
def crud(request):
    return render(request, "panels/crud.html")

@login_required
def painel_avisos_motorista(request):
    avisos = Aviso.objects.all()

    context = {
        'tipo_usuario': 'MOTORISTA',
        'avisos': avisos
    }

    return render(request, "panels/motorista/aviso.html", context)

@login_required
def aviso_delete(request, id_aviso):
    if request.method != 'POST':
        return redirect(acesso_negado)

    aviso = get_object_or_404(Aviso, id_aviso=id_aviso)
    aviso.delete()

    return redirect('avisos_motorista')

@login_required
def aviso_update(request, id_aviso):
    if request.method != 'POST':
        return redirect(acesso_negado)

    aviso = get_object_or_404(Aviso, id_aviso=id_aviso)

    aviso.tipo_aviso = request.POST.get('tipo_aviso')
    aviso.descricao = request.POST.get('descricao')
    aviso.titulo_aviso = request.POST.get('titulo_aviso')
    aviso.tipo_destinatario = request.POST.get('tipo_destinatario')

    aviso.save()

    return redirect('avisos_motorista')

@login_required
def aviso_create(request):
    if request.method != 'POST':
        return redirect(acesso_negado)

    tipo_aviso = request.POST.get('tipo_aviso')
    descricao = request.POST.get('descricao')
    titulo_aviso = request.POST.get('titulo_aviso')
    tipo_destinatario = request.POST.get('tipo_destinatario')

    Aviso.objects.create(
        tipo_aviso=tipo_aviso,
        titulo_aviso=titulo_aviso,
        descricao=descricao,
        tipo_destinatario=tipo_destinatario,
        autor=request.user.username
    )

    return redirect('avisos_motorista')


def acesso_negado(request):
    return render(request, '403.html', status=403)