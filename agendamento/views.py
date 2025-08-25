from django.shortcuts import render
from django.views.generic import ListView, CreateView, DeleteView
from agendamento.models import Agendamento
from agendamento.forms import CriarAgendamentoForm
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin


class ListarAgendamentos(LoginRequiredMixin, ListView):
    model = Agendamento
    template_name = 'agendamento/listar_agendamentos.html'
    context_object_name = 'agendamentos'


class CriarAgendamentosView(LoginRequiredMixin, CreateView):
    model = Agendamento
    template_name = 'agendamento/criar_agendamentos.html'
    success_url = reverse_lazy('listar_agendamentos_view')
    form_class = CriarAgendamentoForm


class DeletarAgendamentosView(LoginRequiredMixin, DeleteView):
    model = Agendamento
    template_name = 'agendamento/deletar_agendamentos.html'
    success_url = reverse_lazy('listar_agendamentos_view')
