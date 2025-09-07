from django.shortcuts import render, redirect, get_object_or_404
from clientes.forms import CadastrarClienteForm
from clientes.models import Cliente
from django.urls import reverse_lazy
from django.contrib import messages
from django.views.generic import ListView, CreateView, DetailView, DeleteView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.paginator import Paginator

def listar_clientes(request):
    clientes = Cliente.objects.all().order_by('nome')
    html_paginacao = ''

    page = Paginator(clientes, 10)
    page_number = request.GET.get('page')
    page_obj = page.get_page(page_number)

    if clientes.count() > 10:
        html_paginacao = '<nav aria-label="Page navigation"><ul class="pagination paginator justify-content-center">'

        if page_obj.has_previous():
            html_paginacao += f'<li class="page-item"><a class="page-link" href="?page={page_obj.previous_page_number()}">&laquo;</a></li>'
        else:
            html_paginacao += '<li class="page-item disabled"><span class="page-link">&laquo;</span></li>'

        for num in page_obj.paginator.page_range:
            if num == page_obj.number:
                html_paginacao += f'<li class="page-item active"><span class="page-link" style="background-color: transparent; border: none; color: #243651;">{num}</span></li>'
            else:
                html_paginacao += f'<li class="page-item"><a class="page-link" href="?page={num} "style="color:#a6adb0; border:2px solid #95a5a6;">{num}</a></li>'

        if page_obj.has_next():
            html_paginacao += f'<li class="page-item"><a class="page-link" href="?page={page_obj.next_page_number()}">&raquo;</a></li>'
        else:
            html_paginacao += '<li class="page-item disabled"><span class="page-link">&raquo;</span></li>'

        html_paginacao += '</ul></nav>'

    if request.method == 'GET':
        search = request.GET.get('search')
        if search:
            clientes= Cliente.objects.filter(nome__icontains=search).order_by('nome')
            page = Paginator(clientes, 10)
            page_number = request.GET.get('page')
            page_obj = page.get_page(page_number)

    contexto = {
        'page_obj': page_obj,
        'html_paginacao': html_paginacao,
    }

    return render(request, 'clientes/listar_clientes.html', contexto)


class CriarCliente(LoginRequiredMixin, CreateView):
    model = Cliente
    form_class = CadastrarClienteForm
    template_name = 'clientes/cadastrar_cliente.html'
    success_url = reverse_lazy('list_cliente_view')
    
    def form_valid(self, form):
        messages.success(self.request, 'Cliente cadastrado com sucesso.')
        return super().form_valid(form)


class EditarCliente(LoginRequiredMixin, UpdateView):
    model = Cliente
    template_name = 'clientes/editar_cliente.html'
    success_url = reverse_lazy('list_cliente_view')
    form_class = CadastrarClienteForm

    def form_valid(self, form):
        messages.success(self.request, 'Cliente alterado com sucesso.')
        return super().form_valid(form)


class DeletarCliente(LoginRequiredMixin, DeleteView):
    model = Cliente
    template_name = 'clientes/deletar_cliente.html'
    success_url = reverse_lazy('list_cliente_view')

   

        
    



