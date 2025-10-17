from django.shortcuts import render, redirect
from .models import Projeto
from datetime import date
from reportlab.pdfgen import canvas
from django.http import HttpResponse
from .forms import ProjetoForm

def dashboard(request):
    projetos_ativos = Projeto.objects.filter(data_inicio__lte=date.today(), data_fim__gte=date.today())
    return render(request, 'dashboard.html', {'projetos': projetos_ativos})

def cadastro_projeto(request):
    if request.method == 'POST':
        form = ProjetoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ProjetoForm()
    return render(request, 'projetos/cadastro.html', {'form': form})


import json
from django.db.models import Sum

def detalhes_projeto(request, pk):
    projeto = Projeto.objects.get(pk=pk)
    execucoes = projeto.execucoes.all()
    # Dados para gráficos
    datas = [e.data_registro for e in execucoes]
    testes = [e.total_testes_executados for e in execucoes]
    bugs_total = [sum(e.bugs_encontrados.values()) for e in execucoes]
    # ... Outras métricas
    chart_data = json.dumps({'datas': datas, 'testes': testes, 'bugs': bugs_total})
    return render(request, 'projetos/detalhes.html', {'projeto': projeto, 'chart_data': chart_data})


def exportar_relatorio(request, pk):
    projeto = Projeto.objects.get(pk=pk)
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{projeto.nome_projeto}.pdf"'
    p = canvas.Canvas(response)
    # Adicionar dados cadastrais
    p.drawString(100, 800, f"Projeto: {projeto.nome_projeto}")
    # Resumo métricas
    # Inserir gráficos como imagens (gerar via matplotlib e embed)
    # Histórico em tabela
    p.save()
    return response