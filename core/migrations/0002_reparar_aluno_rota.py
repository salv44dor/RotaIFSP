
from django.db import migrations


def criar_tabela_aluno_rota(apps, schema_editor):
    AlunoRota = apps.get_model('core', 'AlunoRota')

    tabelas = schema_editor.connection.introspection.table_names()

    if AlunoRota._meta.db_table not in tabelas:
        schema_editor.create_model(AlunoRota)


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(
            criar_tabela_aluno_rota,
            migrations.RunPython.noop
        ),
    ]
