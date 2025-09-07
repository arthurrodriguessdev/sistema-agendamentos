from django.contrib import admin
from agendamento.models import Agendamento
from agendamento.forms import CriarAgendamentoForm

class AgendamentoAdmin(admin.ModelAdmin):
    list_display = ['cliente', 'servico', 'data_hora', 'status', 'data_criacao']
    search_fields = ['cliente', 'servico']
    form = CriarAgendamentoForm

admin.site.register(Agendamento, AgendamentoAdmin)