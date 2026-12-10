from django.urls import path
from .views import *

urlpatterns = [
    path("", root, name="root"),

    path("403", acesso_negado, name="acesso_negado"),

    path("login", login_view, name="login"),
    path("login/", login_view, name="login"),
    path("logout", logout_view, name="logout"),
    path("logout/", logout_view, name="logout"),

    path("register", register_root_view, name="register_root"),
    path("register/", register_root_view, name="register_root"),
    path("register/1", register1_view, name="register_1"),
    path("register/2", register2_view, name="register_2"),
    path("register/finalizar", finalizar_cadastro, name="register_finalizar"),

    path("painel", painel_root, name="painel_root"),
    path("painel/", painel_root, name="painel_root"),

    path("painel/aluno", painel_aluno, name="aluno"),
    path("painel/aluno/avisos", painel_avisos_aluno, name="avisos_aluno"),
    path("painel/aluno/rota", painel_rota_aluno, name="rota_aluno"),
    path("painel/aluno/ajuda", painel_aluno_ajuda, name="aluno_ajuda"),

    path("painel/motorista", painel_motorista, name="motorista"),
    path("painel/motorista/avisos", painel_avisos_motorista, name="avisos_motorista"),
    path("painel/motorista/veiculo", meu_veiculo_motorista, name="veiculo_motorista"),
    path("painel/motorista/ajuda", painel_motorista_ajuda, name="motorista_ajuda"),

    path("veiculo/alterar/<int:id_veiculo>", alterar_veiculo, name="alterar_veiculo"),

    path("painel/painel_crud", admin_view, name="painel_crud"),

    path("avisos/delete/<int:id_aviso>", aviso_delete, name="aviso_delete"),
    path("avisos/update/<int:id_aviso>", aviso_update, name="aviso_update"),
    path("avisos/create", aviso_create, name="aviso_create"),
]