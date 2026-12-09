from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from django.contrib.auth.hashers import check_password
from django.views.decorators.http import require_POST
from datetime import date
import re
from django.db import transaction, IntegrityError
from .models import *


import logging

logger = logging.getLogger(__name__)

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

def finalizar_cadastro(request):

    if request.method == 'POST':

        nome = request.POST.get('user')
        telefone = request.POST.get('phone')
        cpf = request.POST.get('cpf')
        nascimento = request.POST.get('data_nascimento')

        rua = request.POST.get('rua')
        bairro = request.POST.get('bairro')
        numero = request.POST.get('num_casa')
        cidade = request.POST.get('cidade')

        email = request.POST.get('email')
        curso = request.POST.get('curso')
        prontuario = 'VP' + request.POST.get('prontuario')
        senha = request.POST.get('password')

        if not all([
            nome, telefone, cpf, nascimento,
            rua, bairro, numero, cidade,
            email, curso, prontuario, senha
        ]):
            messages.error(request, 'Preencha todos os campos.')
            return redirect('/register/2')

        if User.objects.filter(username=email).exists():
            messages.error(request, 'E-mail já cadastrado.')
            return redirect('/register/2')

        if Aluno.objects.filter(cpf=cpf).exists():
            messages.error(request, 'CPF já cadastrado.')
            return redirect('/register/2')

        try:
            with transaction.atomic():

                usuario = User.objects.create_user(
                    username=email,
                    email=email,
                    password=senha
                )

                Aluno.objects.create(
                    usuario=usuario,
                    nome_completo=nome,
                    telefone=telefone,
                    cpf=cpf,
                    data_nascimento=nascimento,
                    rua=rua,
                    bairro=bairro,
                    numero_casa=numero,
                    cidade=cidade,
                    curso=curso,
                    prontuario=prontuario
                )

            messages.success(
                request,
                'Cadastro enviado para análise!'
            )

            return redirect('/login')

        except Exception as e:
            logger.exception("ERRO AO FINALIZAR CADASTRO")

            messages.error(
                request,
                f'Erro ao realizar cadastro: {str(e)}'
            )

            return redirect('/register/2')

            return redirect('/register/2')

    return redirect('/register/2')

def login_view(request):

    if request.method == "POST":

        identificador = request.POST.get("user", "").strip()
        senha = request.POST.get("password", "")

        usuario = None

        # PRIMEIRO: procura aluno
        aluno = Aluno.objects.select_related("usuario").filter(
            cpf=identificador
        ).first()

        if not aluno:
            aluno = Aluno.objects.select_related("usuario").filter(
                prontuario=identificador
            ).first()

        if aluno:
            usuario = aluno.usuario

        # SEGUNDO: se não encontrou aluno, procura motorista
        if usuario is None:

            motorista = Motorista.objects.select_related("usuario").filter(
                cpf=identificador
            ).first()

            if not motorista:
                motorista = Motorista.objects.select_related("usuario").filter(
                    cnh=identificador
                ).first()

            if motorista:
                usuario = motorista.usuario

        # TERCEIRO: verifica a senha
        if usuario is not None and usuario.check_password(senha):

            login(request, usuario)

            return redirect(painel_root)

        messages.error(
            request,
            "CPF, prontuário, CNH ou senha incorretos."
        )

    return render(request, "user/login.html")

@login_required
def logout_view(request):
    logout(request)
    return redirect(root)

@login_required
def painel_root(request):

    if Aluno.objects.filter(usuario=request.user).exists():
        return redirect(painel_aluno)
    elif Motorista.objects.filter(usuario=request.user).exists():
        return redirect(painel_motorista)
    elif request.user.is_superuser:
        return redirect(crud)

    return redirect(crud)

@login_required
def painel_aluno(request):
    if not Aluno.objects.filter(usuario=request.user).exists():
        return redirect('acesso_negado')

    aluno = get_object_or_404(
        Aluno,
        usuario=request.user
    )

    avisos = Aviso.objects.order_by("-data_criacao")[:5]

    context = {
        'tipo_usuario': 'ALUNO',
        'avisos_recentes': avisos,
        'rota': 'a',
        'aluno': aluno
    }

    return render(request, "panels/aluno/inicio.html", context)

@login_required
def painel_avisos_aluno(request):
    if not Aluno.objects.filter(usuario=request.user).exists():
        return redirect('acesso_negado')
    
    avisos = Aviso.objects.all()

    context = {
        'tipo_usuario': 'ALUNO',
        'avisos': avisos
    }

    return render(request, "panels/aluno/aviso.html", context)

@login_required
def painel_motorista(request):
    if not Motorista.objects.filter(usuario=request.user).exists():
        return redirect('acesso_negado')

    motorista = get_object_or_404(
        Motorista,
        usuario=request.user
    )

    context = {
        'tipo_usuario': 'MOTORISTA',
        'motorista': motorista
    }

    return render(
        request,
        "panels/motorista/inicio.html",
        context
    )

@login_required
def meu_veiculo_motorista(request):
    if not Motorista.objects.filter(usuario=request.user).exists():
        return redirect('acesso_negado')
    
    veiculo = Veiculo.objects.all()

    context = {
        'veiculo': veiculo
    }

    return render(request, "panels/motorista/veiculo.html", context)

@login_required
def painel_avisos_motorista(request):
    if not Motorista.objects.filter(usuario=request.user).exists():
        return redirect('acesso_negado')
    
    avisos = Aviso.objects.all()

    context = {
        'tipo_usuario': 'MOTORISTA',
        'avisos': avisos
    }

    return render(request, "panels/motorista/aviso.html", context)




@login_required
def aviso_delete(request, id_aviso):
    if not Motorista.objects.filter(usuario=request.user).exists():
        return redirect('acesso_negado')

    if request.method != 'POST':
        return redirect(acesso_negado)

    aviso = get_object_or_404(Aviso, id_aviso=id_aviso)
    aviso.delete()

    return redirect('avisos_motorista')

@login_required
def aviso_update(request, id_aviso):
    if not Motorista.objects.filter(usuario=request.user).exists():
            return redirect('acesso_negado')
    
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
    if not Motorista.objects.filter(usuario=request.user).exists():
            return redirect('acesso_negado')
    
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





@login_required
def crud(request):
    return render(request, "panels/crud.html")


def acesso_negado(request):
    return render(request, '403.html', status=403)
