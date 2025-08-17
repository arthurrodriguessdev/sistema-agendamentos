from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from agendamento.models import ControleAgendamento, Agendamento
from clientes.models import ControleCliente
from django.utils import timezone

@login_required
def home_view(request):
    agendamento = ControleAgendamento.objects.order_by('-created_at').first()
    cliente = ControleCliente.objects.order_by('-created_at').first()
    
    inicio_dia = timezone.now().replace(hour=0, minute=0, second=0, microsecond=0)
    fim_dia = timezone.now().replace(hour=23, minute=59, second=59, microsecond=59)
    data_hoje = timezone.now()

    agendamento_hoje = Agendamento.objects.filter(data_hora__range=(inicio_dia, fim_dia)).order_by('data_hora')

    controle = {
        'cliente': cliente,
        'agendamento': agendamento,
        'agendamento_hoje': agendamento_hoje,
        
    }
    

    return render(request, 'home.html', controle)
