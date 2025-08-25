from django.shortcuts import render
from django.urls import reverse_lazy
from servicos.models import Servico
from django.views.generic import ListView, UpdateView, CreateView, DetailView, DeleteView
from servicos.forms import CriarServicoForm
from django.contrib.auth.mixins import LoginRequiredMixin


class ListarServicoView(LoginRequiredMixin, ListView):
    model = Servico
    template_name = 'servicos/listar_servicos.html'
    context_object_name = 'servicos'
    paginate_by = 5

    #Filtragem de pesquisa
    def get_queryset(self):
        servicos = super().get_queryset().order_by('nome')
        search = self.request.GET.get('search')

        if search:
            servicos = Servico.objects.filter(nome__icontains=search)
        return servicos


class CriarServicoView(LoginRequiredMixin, CreateView):
    model = Servico
    template_name = 'servicos/criar_servicos.html'
    success_url = reverse_lazy('listar_servicos_view')
    form_class = CriarServicoForm


class DeletarServicoView(LoginRequiredMixin, DeleteView):
    model = Servico
    template_name = 'servicos/deletar_servicos.html'
    success_url = reverse_lazy('listar_servicos_view')

