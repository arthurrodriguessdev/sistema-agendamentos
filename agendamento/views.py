from django.shortcuts import render
from django.views.generic import CreateView, DeleteView, UpdateView
from agendamento.models import Agendamento
from agendamento.forms import CriarAgendamentoForm
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.paginator import Paginator
from django.contrib import messages


def listar_agendamentos(request):
    agendamentos = Agendamento.objects.all().order_by('cliente')
    status = request.GET.get('status')

    if status:
        agendamentos = agendamentos.filter(status=status)

    html_paginacao = ''

    page = Paginator(agendamentos, 10)
    page_number = request.GET.get('page')
    page_obj = page.get_page(page_number)

    if status:
        status_query = "&status=" + status
    else:
        status_query = ""

    if agendamentos.count() > 10:
        html_paginacao = '<nav aria-label="Page navigation"><ul class="pagination paginator justify-content-center">'

        if page_obj.has_previous():
            html_paginacao += f'<li class="page-item"><a class="page-link" href="?page={page_obj.previous_page_number()}{status_query}">&laquo;</a></li>'
        else:
            html_paginacao += '<li class="page-item disabled"><span class="page-link">&laquo;</span></li>'

        for num in page_obj.paginator.page_range:
            if num == page_obj.number:
                html_paginacao += f'<li class="page-item active"><span class="page-link" style="background-color: transparent; border: none; color: #243651;">{num}</span></li>'
            else:
                html_paginacao += f'<li class="page-item"><a class="page-link" href="?page={num}{status_query}" style="color:#a6adb0; border:2px solid #95a5a6;">{num}</a></li>'

        if page_obj.has_next():
            html_paginacao += f'<li class="page-item"><a class="page-link" href="?page={page_obj.next_page_number()}{status_query}">&raquo;</a></li>'
        else:
            html_paginacao += '<li class="page-item disabled"><span class="page-link">&raquo;</span></li>'

        html_paginacao += '</ul></nav>'

    contexto = {
        'page_obj': page_obj,
        'html_paginacao': html_paginacao,
        'status': status,
    }

    return render(request, 'agendamento/listar_agendamentos.html', contexto)


class CriarAgendamentosView(LoginRequiredMixin, CreateView):
    model = Agendamento
    template_name = 'agendamento/criar_agendamentos.html'
    success_url = reverse_lazy('listar_agendamentos_view')
    form_class = CriarAgendamentoForm

    def form_valid(self, form):
        messages.success(self.request, 'Serviço cadastrado com sucesso.')
        return super().form_valid(form)


class DeletarAgendamentosView(LoginRequiredMixin, DeleteView):
    model = Agendamento
    template_name = 'agendamento/deletar_agendamentos.html'
    success_url = reverse_lazy('listar_agendamentos_view')

class EditarAgendamentosView(LoginRequiredMixin, UpdateView):
    model=Agendamento
    template_name='agendamento/editar_agendamento.html'
    success_url = reverse_lazy('listar_agendamentos_view')
    form_class = CriarAgendamentoForm

    def form_valid(self, form):
        messages.success(self.request, 'Agendamento alterado com sucesso.')
        return super().form_valid(form)

    
