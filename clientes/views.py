from django.shortcuts import render, redirect, get_object_or_404
from clientes.forms import CadastrarClienteForm
from clientes.models import Cliente
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, DeleteView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.paginator import Paginator

class ListarClientes(ListView):
    model = Cliente
    template_name = 'clientes/listar_clientes.html'
    context_object_name = 'clientes'
    paginate_by = 5

    def get_queryset(self):
        clientes = super().get_queryset().order_by('nome')
        search = self.request.GET.get('search')

        if search:
            clientes = Cliente.objects.all().filter(nome__icontains=search)

        return clientes


class CriarCliente(LoginRequiredMixin, CreateView):
    model = Cliente
    form_class = CadastrarClienteForm
    template_name = 'clientes/cadastrar_cliente.html'
    success_url = reverse_lazy('list_cliente_view')


class EditarCliente(LoginRequiredMixin, UpdateView):
    model = Cliente
    template_name = 'clientes/editar_cliente.html'
    success_url = reverse_lazy('list_cliente_view')
    form_class = CadastrarClienteForm


class DeletarCliente(LoginRequiredMixin, DeleteView):
    model = Cliente
    template_name = 'clientes/deletar_cliente.html'
    success_url = reverse_lazy('list_cliente_view')

   

        
    



