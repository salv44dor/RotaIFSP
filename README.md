# 🚍 ROTA IFSP
### Aplicação Web para Auxílio no Transporte Escolar

O **ROTA IFSP** é uma aplicação web desenvolvida com o objetivo de centralizar e facilitar a comunicação relacionada ao transporte escolar do Instituto Federal de São Paulo (IFSP).

O sistema busca reduzir problemas de comunicação causados pela utilização de diferentes grupos de mensagens, reunindo informações sobre rotas, horários, motoristas, veículos e avisos em um único ambiente.

O projeto foi desenvolvido como parte do Projeto Integrador do curso Técnico em Informática Integrado ao Ensino Médio do IFSP – Campus Votuporanga.

---

## 📌 Funcionalidades

- **Avisos:** publicação e visualização de comunicados relacionados ao transporte.
- **Rotas:** gerenciamento e consulta das rotas disponíveis.
- **Horários:** organização dos horários de transporte.
- **Pontos de embarque:** identificação dos locais de embarque dos estudantes.
- **Motoristas:** gerenciamento das informações dos motoristas.
- **Veículos:** cadastro e acompanhamento dos veículos.
- **Usuários:** gerenciamento de acesso conforme o perfil do usuário.

---

## 🛠️ Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal |
| Django | Framework para desenvolvimento web |
| PostgreSQL | Banco de dados relacional |
| HTML5 | Estrutura das páginas |
| CSS3 | Estilização |
| JavaScript | Interatividade |
| Bootstrap 5 | Componentes e responsividade |
| Render | Hospedagem da aplicação |
| Neon | Hospedagem do banco de dados PostgreSQL |

---

## 📋 Requisitos

Para executar o projeto localmente, é necessário:

- Windows 10 ou superior;
- Conexão com a internet;
- Acesso a um banco de dados PostgreSQL;
- Repositório do projeto baixado.

**Observação:** o projeto possui uma versão portátil do Python na pasta `runtime/python`, dispensando a instalação manual dessa linguagem no computador.

---

## 🚀 Instalação e execução local

### 1. Baixar o projeto

Clone o repositório utilizando o Git:

```bash
git clone https://github.com/salv44dor/RotaIFSP.git
```

Entre na pasta do projeto:

```bash
cd RotaIFSP
```

Também é possível baixar o projeto pelo botão **Code → Download ZIP** no GitHub.

### 2. Iniciar a aplicação

Na pasta principal do projeto, execute:

```text
INICIAR_WEB.bat
```

O inicializador executará o servidor Django e abrirá automaticamente o navegador no endereço:

http://127.0.0.1:8000

A aplicação estará disponível localmente enquanto o servidor estiver em execução.

### 3. Encerrar a aplicação

Para encerrar o servidor, execute:

```text
ENCERRAR_WEB.bat
```

---

## 🌐 Acesso pela internet

O ROTA IFSP também possui uma versão hospedada na plataforma Render.

**Aplicação:** https://rotaifsp.onrender.com

A versão hospedada utiliza um banco de dados PostgreSQL e não exige instalação local para sua utilização.

---

## 🗂️ Estrutura do projeto

```text
RotaIFSP/
│
├── core/                  # Aplicação principal Django
├── rotaifsp/              # Configurações do projeto
├── runtime/python/        # Python portátil
├── static/                # Arquivos estáticos
├── staticfiles/           # Arquivos coletados pelo Django
│
├── manage.py              # Gerenciador Django
├── requirements.txt       # Dependências do ambiente de hospedagem
├── requirements-portable.txt
├── build.sh               # Script de preparação para deploy
│
├── .env.example           # Modelo de variáveis de ambiente
├── INICIAR_WEB.bat        # Inicialização da aplicação
├── ENCERRAR_WEB.bat       # Encerramento da aplicação
└── README.md              # Documentação do projeto
```

---

## 👨‍💻 Desenvolvimento

Projeto desenvolvido no Instituto Federal de Educação, Ciência e Tecnologia de São Paulo – Campus Votuporanga.

**Curso:** Técnico em Informática Integrado ao Ensino Médio.

**Desenvolvedores:** Eduardo Duarte Salvador e Guilherme Henrique Moreira de Oliveira.

**Repositório:** https://github.com/salv44dor/RotaIFSP

**Objetivo:** utilizar a tecnologia para facilitar a comunicação e a organização do transporte escolar.