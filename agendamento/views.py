from django.shortcuts import render
from django.views.generic import CreateView, DeleteView
from agendamento.models import Agendamento
from agendamento.forms import CriarAgendamentoForm
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.paginator import Paginator


def listar_agendamentos(request):
    agendamentos = Agendamento.objects.all().order_by('cliente')
    html_paginacao = ''

    page = Paginator(agendamentos, 10)
    page_number = request.GET.get('page')
    page_obj = page.get_page(page_number)

    if agendamentos.count() > 10:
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

    contexto = {
        'page_obj': page_obj,
        'html_paginacao': html_paginacao
    }

    return render(request, 'agendamento/listar_agendamentos.html', contexto)


class CriarAgendamentosView(LoginRequiredMixin, CreateView):
    model = Agendamento
    template_name = 'agendamento/criar_agendamentos.html'
    success_url = reverse_lazy('listar_agendamentos_view')
    form_class = CriarAgendamentoForm


class DeletarAgendamentosView(LoginRequiredMixin, DeleteView):
    model = Agendamento
    template_name = 'agendamento/deletar_agendamentos.html'
    success_url = reverse_lazy('listar_agendamentos_view')
