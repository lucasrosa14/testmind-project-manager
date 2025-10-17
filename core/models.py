from django.db import models

# Create your models here.
class Projeto(models.Model):
    TIPO_SISTEMA_CHOICES = [('Web', 'Web'), ('Mobile', 'Mobile'), ('API', 'API'), ('Desktop', 'Desktop'), ('Embarcado', 'Embarcado')]
    ENVIRONMENT_CHOICES = [('Staging', 'Staging'), ('Production', 'Production'), ('Homologação', 'Homologação')]
    PLANO_CONTRATADO_CHOICES = [('Pacote Fechado', 'Pacote Fechado'), ('Projeto Fechado', 'Projeto Fechado'), ('Contrato por Hora', 'Contrato por Hora')]

    nome_contratante = models.CharField(max_length=255)
    nome_projeto = models.CharField(max_length=255)
    tipo_sistema = models.CharField(max_length=50, choices=TIPO_SISTEMA_CHOICES)
    environment = models.CharField(max_length=50, choices=ENVIRONMENT_CHOICES)
    escopo = models.TextField()
    requisitos = models.TextField()
    casos_de_uso = models.TextField()
    plano_contratado = models.CharField(max_length=50, choices=PLANO_CONTRATADO_CHOICES)
    data_inicio = models.DateField()
    data_fim = models.DateField()
    # Associação com Framework (adicionada em 5.3)
    framework = models.ForeignKey('FrameworkTeste', on_delete=models.SET_NULL, null=True)

class ExecucaoTeste(models.Model):
    SEVERIDADE_CHOICES = [('Crítico', 'Crítico'), ('Major', 'Major'), ('Minor', 'Minor'), ('Trivial', 'Trivial')]
    STATUS_CHOICES = [('Em Execução', 'Em Execução'), ('Pausado', 'Pausado'), ('Concluído', 'Concluído')]

    projeto = models.ForeignKey(Projeto, on_delete=models.CASCADE, related_name='execucoes')
    data_registro = models.DateField(auto_now_add=True)
    total_testes_executados = models.IntegerField()
    total_cenarios_cobertos = models.IntegerField()
    bugs_encontrados = models.JSONField(default=dict)  # Ex: {'Crítico': 5, 'Major': 3, ...}
    plano_de_acao_atual = models.TextField()
    status_projeto = models.CharField(max_length=50, choices=STATUS_CHOICES)

class FrameworkTeste(models.Model):
    nome_framework = models.CharField(max_length=255)
    descricao = models.TextField()
    metodologia_associada = models.CharField(max_length=255)