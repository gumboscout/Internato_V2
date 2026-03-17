from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import Estudante


def dashboard(request):
    # Vamos pedir à base de dados para contar os alunos
    total_alunos = Estudante.objects.count()
    alunos_activos = Estudante.objects.filter(situacao='ACT').count()

    # Preparamos um "pacote" com esses dados para enviar para o ecrã
    contexto = {
        'total_alunos': total_alunos,
        'alunos_activos': alunos_activos,
        'no_internato': 0,  # Vamos preencher isto mais tarde
        'receitas_mes': 0,  # Vamos preencher isto mais tarde
    }

    # Dizemos ao Django para mostrar a página HTML com estes dados
    return render(request, 'internato/dashboard.html', contexto)


from django.shortcuts import render
from django.db.models import Sum
# Importamos os teus modelos (ajusta os nomes se estiverem diferentes no teu models.py)
from .models import Estudante, Curso, Quarto, Pagamento, Ocorrencia


def dashboard(request):
    # 1. Contagens Reais (vai à base de dados contar)
    total_alunos = Estudante.objects.count()

    # Exemplo: Se tiveres um campo 'activo' no modelo Estudante, seria Estudante.objects.filter(activo=True).count()
    # Por agora, vamos assumir que todos estão ativos para não dar erro
    alunos_activos = Estudante.objects.count()

    # Exemplo: Contar quantos quartos estão ocupados ou quantos alunos têm quarto
    no_internato = Quarto.objects.count()

    cursos_activos = Curso.objects.count()
    total_ocorrencias = Ocorrencia.objects.count()

    # 2. Lógica Financeira (Soma todos os pagamentos)
    # Se o teu modelo Pagamento tiver um campo chamado 'valor', isto soma tudo:
    # receitas = Pagamento.objects.aggregate(total=Sum('valor'))['total']
    # receitas_mes = receitas if receitas else "0,00"
    receitas_mes = "0,00"  # Deixo fixo por agora para não dar erro se o teu modelo for diferente

    # 3. Listagens Dinâmicas (Busca os últimos 5 registos para as tabelas)
    # ultimos_pagamentos = Pagamento.objects.all().order_by('-id')[:5]
    # ultimas_ocorrencias = Ocorrencia.objects.all().order_by('-id')[:5]
    ultimos_pagamentos = []  # Vazio por enquanto para a tabela não quebrar
    ultimas_ocorrencias = []

    # 4. Enviar tudo empacotado para o HTML
    context = {
        'total_alunos': total_alunos,
        'alunos_activos': alunos_activos,
        'no_internato': no_internato,
        'cursos_activos': cursos_activos,
        'receitas_mes': receitas_mes,
        'total_ocorrencias': total_ocorrencias,
        'ultimos_pagamentos': ultimos_pagamentos,
        'ultimas_ocorrencias': ultimas_ocorrencias,
    }

    return render(request, 'internato/dashboard.html', context)