from django.conf import settings
from django.db import models


# ==========================================
# USUÁRIOS
# ==========================================

class Aluno(models.Model):

    class Status(models.TextChoices):
        PENDENTE = 'PENDENTE', 'Pendente'
        APROVADO = 'APROVADO', 'Aprovado'
        REJEITADO = 'REJEITADO', 'Rejeitado'

    id_aluno = models.AutoField(primary_key=True)

    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='perfil_aluno'
    )

    nome_completo = models.CharField(max_length=50)
    cpf = models.CharField(max_length=14, unique=True)
    telefone = models.CharField(max_length=16)
    data_criacao = models.DateField(auto_now_add=True)

    data_nascimento = models.DateField()
    rua = models.CharField(max_length=100)
    bairro = models.CharField(max_length=100)
    numero_casa = models.IntegerField()
    cidade = models.CharField(max_length=50)

    curso = models.CharField(max_length=30)
    prontuario = models.CharField(max_length=20, unique=True)

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDENTE
    )

    rotas = models.ManyToManyField(
        'Rota',
        through='AlunoRota',
        related_name='alunos',
        blank=True
    )

    class Meta:
        db_table = 'aluno'

    def __str__(self):
        return self.nome_completo


class Motorista(models.Model):

    id_motorista = models.AutoField(primary_key=True)

    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='perfil_motorista'
    )

    nome_completo = models.CharField(max_length=50)
    cpf = models.CharField(max_length=14, unique=True)
    telefone = models.CharField(max_length=15)
    cnh = models.CharField(max_length=11, unique=True)
    data_criacao = models.DateField(auto_now_add=True)

    class Meta:
        db_table = 'motorista'

    def __str__(self):
        return self.nome_completo



# ==========================================
# VEÍCULOS
# ==========================================

class Veiculo(models.Model):

    class Status(models.TextChoices):
        EM_ROTA = 'EM_ROTA', 'Em rota'
        PARADO = 'PARADO', 'Parado'
        MANUTENCAO = 'MANUTENCAO', 'Em manutenção'

    id_veiculo = models.AutoField(primary_key=True)
    placa = models.CharField(max_length=7, unique=True)
    modelo = models.CharField(max_length=20)
    cod_chassi = models.CharField(max_length=17, unique=True)
    ano = models.IntegerField()
    capacidade = models.IntegerField(default=0)
    estado = models.CharField(
        max_length=12,
        choices=Status.choices
    )

    class Meta:
        db_table = 'veiculo'

    def __str__(self):
        return self.placa


# ==========================================
# ROTAS
# ==========================================

class Rota(models.Model):

    class Status(models.TextChoices):
        EM_PERCURSO = 'EM_PERCURSO', 'Em percurso'
        CONCLUIDA = 'CONCLUIDA', 'Concluída'

    id_rota = models.AutoField(primary_key=True)

    veiculo = models.ForeignKey(
        Veiculo,
        on_delete=models.PROTECT,
        db_column='id_veiculo',
        related_name='rotas'
    )

    motorista = models.ForeignKey(
        Motorista,
        on_delete=models.PROTECT,
        db_column='id_motorista',
        related_name='rotas'
    )

    nome_rota = models.CharField(max_length=40)
    descricao = models.TextField(blank=True, null=True)

    estado = models.CharField(
        max_length=12,
        choices=Status.choices
    )

    class Meta:
        db_table = 'rota'

    def __str__(self):
        return self.nome_rota


class AlunoRota(models.Model):

    class TipoTrajeto(models.TextChoices):
        IDA = 'IDA', 'Ida'
        VOLTA = 'VOLTA', 'Volta'

    id_aluno_rota = models.AutoField(primary_key=True)

    aluno = models.ForeignKey(
        Aluno,
        on_delete=models.CASCADE,
        related_name='vinculos_rotas'
    )

    rota = models.ForeignKey(
        Rota,
        on_delete=models.CASCADE,
        related_name='vinculos_alunos'
    )

    tipo_trajeto = models.CharField(
        max_length=5,
        choices=TipoTrajeto.choices
    )

    class Meta:
        db_table = 'aluno_rota'
        unique_together = ('aluno', 'rota', 'tipo_trajeto')

    def __str__(self):
        return f'{self.aluno} - {self.rota} ({self.tipo_trajeto})'


# ==========================================
# PONTOS
# ==========================================

class Ponto(models.Model):

    id_ponto = models.AutoField(primary_key=True)

    rota = models.ForeignKey(
        Rota,
        on_delete=models.CASCADE,
        db_column='id_rota',
        related_name='pontos'
    )

    nome_ponto = models.CharField(max_length=40, unique=True)
    rua = models.CharField(max_length=40)
    bairro = models.CharField(max_length=40)
    numero = models.IntegerField(blank=True, null=True)
    ordem = models.IntegerField()

    latitude = models.FloatField(unique=True)
    longitude = models.FloatField(unique=True)

    horario_previsto = models.CharField(max_length=5)

    class Meta:
        db_table = 'ponto'

    def __str__(self):
        return self.nome_ponto


# ==========================================
# AVISOS
# ==========================================

class Aviso(models.Model):

    class Destinatario(models.TextChoices):
        TODOS = 'TODOS', 'Todos'
        ALUNOS = 'ALUNOS', 'Alunos'
        MOTORISTAS = 'MOTORISTAS', 'Motoristas'

    class TiposAvisos(models.TextChoices):
            EMERGENCIA = 'EMERGENCIA', 'Emergência'
            EVENTO = 'EVENTO', 'Evento'
            INFORMACAO = 'INFORMACAO', 'Informação'

    id_aviso = models.AutoField(primary_key=True)
    titulo_aviso = models.CharField(max_length=100)
    descricao = models.TextField()
    autor = models.CharField(max_length=50)

    data_criacao = models.DateTimeField(auto_now_add=True)

    tipo_destinatario = models.CharField(
        max_length=10,
        choices=Destinatario.choices
    )

    tipo_aviso = models.CharField(
        max_length=11,
        choices=TiposAvisos.choices,
        default='INFORMACAO'
    )

    class Meta:
        db_table = 'aviso'
        ordering = ['-data_criacao']

    def __str__(self):
        return self.titulo_aviso