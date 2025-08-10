from django.shortcuts import render
from django.views.generic import ListView, CreateView
from agendamento.models import Agendamento
from agendamento.forms import CriarAgendamentoForm


class ListarAgendamentos(ListView):
    model = Agendamento
    template_name = 'agendamento/listar_agendamentos.html'
    context_object_name = 'agendamentos'


class CriarAgendamentosView(CreateView):
    model = Agendamento
    template_name = 'agendamento/criar_agendamentos.html'
    success_url = 'listar_agendamentos_view'
    form_class = CriarAgendamentoForm
