from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.db.models import Q
from django.db import transaction
from .models import *


import logging

logger = logging.getLogger(__name__)

def root(request):
    if not request.user.is_authenticated:
        return redirect(login_view)
    return redirect(painel_root)

def register_root_view(requset):
    return redirect(register1_view)

def register1_view(request):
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


def login_view(request):
    if request.user.is_authenticated:
        return redirect('painel_root')

    if request.method == "POST":
        identificador = request.POST.get("user", "").strip()
        senha = request.POST.get("password", "")

        usuario = User.objects.filter(
            username=identificador,
            is_superuser=True
        ).first()

        if usuario and usuario.check_password(senha):
            login(request, usuario)
            return redirect('painel_root')

        aluno = Aluno.objects.select_related("usuario").filter(
            Q(cpf=identificador) |
            Q(prontuario=identificador)
        ).first()

        motorista = None
        usuario = None

        if aluno:
            usuario = aluno.usuario
        else:
            motorista = Motorista.objects.select_related("usuario").filter(
                Q(cpf=identificador) |
                Q(cnh=identificador)
            ).first()

            if motorista:
                usuario = motorista.usuario

        if usuario and usuario.check_password(senha):

            if aluno and aluno.status != Aluno.Status.APROVADO:
                messages.error(
                    request,
                    'Seu cadastro ainda não foi aprovado.'
                )
                return redirect('login')

            login(request, usuario)
            return redirect('painel_root')

        messages.error(
            request,
            "Usuário, CPF, prontuário, CNH ou senha incorretos."
        )

    return render(request, "user/login.html")


@login_required
def logout_view(request):
    logout(request)
    return redirect(root)

@login_required
def painel_root(request):
    if request.user.is_superuser:
        return redirect(admin_view)

    aluno = Aluno.objects.filter(
        usuario=request.user
    ).first()

    if aluno:

        if aluno.status == Aluno.Status.PENDENTE:
            messages.warning(
                request,
                'Seu cadastro ainda está aguardando aprovação.'
            )
            return redirect('acesso_negado')

        if aluno.status == Aluno.Status.REJEITADO:
            messages.error(
                request,
                'Seu cadastro foi rejeitado.'
            )
            return redirect('acesso_negado')

        return redirect('aluno')

    motorista = Motorista.objects.filter(
        usuario=request.user
    ).first()

    if motorista:
        return redirect('motorista')

    return redirect('acesso_negado')

@login_required
def painel_aluno(request):

    aluno = get_object_or_404(
        Aluno,
        usuario=request.user,
        status=Aluno.Status.APROVADO
    )

    avisos = Aviso.objects.filter(
        Q(tipo_destinatario='TODOS') |
        Q(tipo_destinatario='ALUNOS')
    ).order_by('-data_criacao')[:5]

    context = {
        'avisos_recentes': avisos,
        'rota': 'a',
    }

    return render(request, 'panels/aluno/inicio.html', context) 

@login_required
def painel_avisos_aluno(request):

    if request.user.is_superuser:
        avisos = Aviso.objects.all().order_by("-data_criacao")
    else:
        avisos = Aviso.objects.filter(
                    Q(tipo_destinatario='TODOS') | Q(tipo_destinatario='ALUNOS')
                ).order_by("-data_criacao")

    aluno = get_object_or_404(
        Aluno,
        usuario=request.user,
        status=Aluno.Status.APROVADO
    )

    return render(
        request,
        'panels/aluno/aviso.html',
        {
            'avisos': avisos,
        }
    )


@login_required
def painel_rota_aluno(request):

    aluno = get_object_or_404(
        Aluno,
        usuario=request.user,
        status=Aluno.Status.APROVADO
    )

    vinculos = aluno.vinculos_rotas.select_related(
        'rota',
        'rota__motorista',
        'rota__veiculo'
    ).prefetch_related(
        'rota__pontos'
    )

    rota_ida = vinculos.filter(
        tipo_trajeto=AlunoRota.TipoTrajeto.IDA
    ).first()

    rota_volta = vinculos.filter(
        tipo_trajeto=AlunoRota.TipoTrajeto.VOLTA
    ).first()

    context = {
        'aluno': aluno,
        'rota_ida': rota_ida.rota if rota_ida else None,
        'rota_volta': rota_volta.rota if rota_volta else None,
        'pontos_ida': rota_ida.rota.pontos.all().order_by('ordem') if rota_ida else [],
        'pontos_volta': rota_volta.rota.pontos.all().order_by('ordem') if rota_volta else [],
    }

    return render(
        request,
        'panels/aluno/minha_rota.html',
        context
    )

@login_required
def painel_aluno_ajuda(request):
    return render(request, 'panels/aluno/ajuda.html')

@login_required
def painel_motorista_ajuda(request):
    return render(request, 'panels/motorista/ajuda.html')




@login_required
def painel_motorista(request):
    avisos = Aviso.objects.filter(
            Q(tipo_destinatario='TODOS') |
            Q(tipo_destinatario='MOTORISTAS')
        ).order_by('-data_criacao')[:5]

    

    motorista = Motorista.objects.filter(
        usuario=request.user
    ).first()

    rotas = Rota.objects.filter(
        motorista=motorista
    )

    if not motorista:
        return redirect('acesso_negado')

    return render(
        request,
        "panels/motorista/inicio.html",

        {'avisos_recentes': avisos,
         'rotas': rotas}
    )

@login_required
def meu_veiculo_motorista(request):
    motorista = Motorista.objects.filter(
        usuario=request.user
    ).first()

    if not motorista:
        return redirect('acesso_negado')

    rota = Rota.objects.filter(motorista=motorista).select_related('veiculo').first()

    veiculo = rota.veiculo if rota else None

    context = {
        'veiculo': veiculo
    }

    return render(request, "panels/motorista/veiculo.html", context)

@login_required
def painel_avisos_motorista(request):

    motorista = Motorista.objects.filter(
        usuario=request.user
    ).first()

    if not motorista:
        return redirect('acesso_negado')

    if request.user.is_superuser:
        avisos = Aviso.objects.all().order_by("-data_criacao")
    else:
        avisos = Aviso.objects.filter(
                    Q(tipo_destinatario='TODOS') | Q(tipo_destinatario='MOTORISTAS') | Q(autor=motorista.nome_completo)
                ).order_by("-data_criacao")
        
    context = {
        'avisos': avisos,
    }

    return render(request, "panels/motorista/aviso.html", context)

@require_POST
@login_required
def alterar_veiculo(request, id_veiculo):
    motorista = Motorista.objects.filter(
        usuario=request.user
    ).first()

    if not motorista:
        return redirect('acesso_negado')

    veiculo = get_object_or_404(Veiculo, id_veiculo=id_veiculo)

    veiculo.estado = request.POST.get('estado')

    veiculo.save()

    return redirect('veiculo_motorista')



@require_POST
@login_required
def aviso_delete(request, id_aviso):

    motorista = Motorista.objects.filter(
        usuario=request.user
    ).first()

    if not motorista:
        return redirect('acesso_negado')

    aviso = get_object_or_404(Aviso, id_aviso=id_aviso)

    if aviso.autor != motorista.nome_completo and not request.user.is_superuser:
        messages.error(
            request,
            "Você não pode apagar este aviso."
        )
        return redirect('avisos_motorista')

    aviso.delete()

    return redirect('avisos_motorista')

@require_POST
@login_required
def aviso_update(request, id_aviso):

    motorista = Motorista.objects.filter(
        usuario=request.user
    ).first()

    if not motorista:
        return redirect('acesso_negado')

    aviso = get_object_or_404(Aviso, id_aviso=id_aviso)

    if aviso.autor != motorista.nome_completo and not request.user.is_superuser:
        messages.error(
            request,
            "Você não pode alterar este aviso."
        )
        return redirect('avisos_motorista')

    aviso.tipo_aviso = request.POST.get('tipo_aviso')
    aviso.descricao = request.POST.get('descricao')
    aviso.titulo_aviso = request.POST.get('titulo_aviso')
    aviso.tipo_destinatario = request.POST.get('tipo_destinatario')

    aviso.save()

    return redirect('avisos_motorista')

@require_POST
@login_required
def aviso_create(request):

    motorista = Motorista.objects.filter(
        usuario=request.user
    ).first()

    if not motorista:
        return redirect('acesso_negado')

    tipo_aviso = request.POST.get('tipo_aviso')
    descricao = request.POST.get('descricao')
    titulo_aviso = request.POST.get('titulo_aviso')
    tipo_destinatario = request.POST.get('tipo_destinatario')

    Aviso.objects.create(
        tipo_aviso=tipo_aviso,
        titulo_aviso=titulo_aviso,
        descricao=descricao,
        tipo_destinatario=tipo_destinatario,
        autor=motorista.nome_completo
    )

    return redirect('avisos_motorista')

@login_required
def admin_view(request):
    return render(request, "panels/admin.html")


def acesso_negado(request):
    return render(request, '403.html', status=403)

def csrf_failure(request, reason=""):
    return render(request, '403.html', status=403)

def error_405(request, exception=None):
    return render(
        request,
        '405.html',
        status=405
    )
