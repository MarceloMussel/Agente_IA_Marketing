from django.shortcuts import render
from .ai_service import gerarConteudo

def iniciar(request):
    if request.method == 'GET':
        return render(request, "index.html")
    if request.method == 'POST':
        plataforma = request.POST.get('plataforma')
        tom = request.POST.get('tom')
        comprimento = request.POST.get('comprimento')
        tema = request.POST.get('tema')
        publico = request.POST.get('publico')
        palavrasChave = request.POST.get('palavrasChave')
        resposta = gerarConteudo(plataforma, tom, comprimento, tema, publico, palavrasChave)
        return render(request, "resposta.html", {"resposta": resposta})
