from django.shortcuts import render
from django.views.generic import ListView, CreateView, DeleteView
from agendamento.models import Agendamento
from agendamento.forms import CriarAgendamentoForm
from django.urls import reverse_lazy


class ListarAgendamentos(ListView):
    model = Agendamento
    template_name = 'agendamento/listar_agendamentos.html'
    context_object_name = 'agendamentos'


class CriarAgendamentosView(CreateView):
    model = Agendamento
    template_name = 'agendamento/criar_agendamentos.html'
    success_url = reverse_lazy('listar_agendamentos_view')
    form_class = CriarAgendamentoForm


class DeletarAgendamentosView(DeleteView):
    model = Agendamento
    template_name = 'agendamento/deletar_agendamentos.html'
    success_url = reverse_lazy('listar_agendamentos_view')
