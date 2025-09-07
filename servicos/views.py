from django.shortcuts import render
from django.urls import reverse_lazy
from servicos.models import Servico
from django.views.generic import ListView, UpdateView, CreateView, DetailView, DeleteView
from servicos.forms import CriarServicoForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.paginator import Paginator
from django.contrib import messages


def listar_servicos(request):
    servicos = Servico.objects.all().order_by('nome')

    page = Paginator(servicos, 10)
    page_number = request.GET.get('page')
    page_obj = page.get_page(page_number)

    html_paginacao = ''

    if servicos.count() > 10:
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
            servicos = Servico.objects.all().filter(nome__icontains=search)
            page = Paginator(servicos, 10)
            page_number = request.GET.get('page')
            page_obj = page.get_page(page_number)

    contexto = {
        'html_paginacao': html_paginacao,
        'page_obj': page_obj
    }

    return render(request, 'servicos/listar_servicos.html', contexto)


class CriarServicoView(LoginRequiredMixin, CreateView):
    model = Servico
    template_name = 'servicos/criar_servicos.html'
    success_url = reverse_lazy('listar_servicos_view')
    form_class = CriarServicoForm

    def form_valid(self, form):
        messages.success(self.request, 'Serviço cadastrado com sucesso.')
        return super().form_valid(form)


class DeletarServicoView(LoginRequiredMixin, DeleteView):
    model = Servico
    template_name = 'servicos/deletar_servicos.html'
    success_url = reverse_lazy('listar_servicos_view')

class EditarServicoView(LoginRequiredMixin, UpdateView):
    model=Servico
    success_url=reverse_lazy('listar_servicos_view')
    form_class=CriarServicoForm
    template_name='servicos/editar_servico.html'

    def form_valid(self, form):
        messages.success(self.request, 'Serviço alterado com sucesso.')
        return super().form_valid(form)

