from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from agendamento.models import Agendamento
from django.http import JsonResponse

@csrf_exempt
def exibir_relatorio(request):
    agendamentos_ativos = Agendamento.objects.filter(status='ativo') #Todos os agendamentos com status ativo

    total_receita = 0
    for i in agendamentos_ativos:
        valor = i.servico.valor
        total_receita += valor

    return JsonResponse({'total_receita': total_receita}, safe=False)
    
    


