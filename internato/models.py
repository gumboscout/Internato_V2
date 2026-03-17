from django.db import models
from django.utils import timezone


# 1. Tabela de Cursos
class Curso(models.Model):
    nome = models.CharField(max_length=100)
    duracao_meses = models.IntegerField(default=12)

    def __str__(self):
        return self.nome


# 2. Tabela de Quartos (Dormitórios)
class Quarto(models.Model):
    numero = models.CharField(max_length=10, unique=True)
    capacidade = models.IntegerField()

    def __str__(self):
        return f"Quarto {self.numero}"


# 3. Tabela de Encarregados de Educação
class Encarregado(models.Model):
    nome = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)

    def __str__(self):
        return self.nome


# 4. Tabela de Estudantes
class Estudante(models.Model):
    SITUACAO_CHOICES = [
        ('ACT', 'Activo'),
        ('INA', 'Inactivo'),
    ]

    nome = models.CharField(max_length=100)
    data_nascimento = models.DateField()
    data_entrada = models.DateField(default=timezone.now)
    situacao = models.CharField(max_length=3, choices=SITUACAO_CHOICES, default='ACT')

    # Ligações (Relacionamentos) com outras tabelas
    curso = models.ForeignKey(Curso, on_delete=models.SET_NULL, null=True)
    encarregado = models.ForeignKey(Encarregado, on_delete=models.SET_NULL, null=True)
    # blank=True e null=True significam que o aluno pode ainda não ter um quarto atribuído
    quarto = models.ForeignKey(Quarto, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.nome


# 5. Tabela de Pagamentos
class Pagamento(models.Model):
    ESTADO_CHOICES = [
        ('PAG', 'Pago'),
        ('PEN', 'Pendente'),
    ]
    estudante = models.ForeignKey(Estudante, on_delete=models.CASCADE)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    data_pagamento = models.DateField(default=timezone.now)
    estado = models.CharField(max_length=3, choices=ESTADO_CHOICES, default='PEN')

    def __str__(self):
        return f"Pagamento: {self.estudante.nome} - {self.valor} MT"


# 6. Tabela de Ocorrências (Disciplina)
class Ocorrencia(models.Model):
    estudante = models.ForeignKey(Estudante, on_delete=models.CASCADE)
    data = models.DateField(default=timezone.now)
    descricao = models.TextField()

    def __str__(self):
        return f"Ocorrência: {self.estudante.nome} ({self.data})"