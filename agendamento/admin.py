from django.contrib import admin
from agendamento.models import Agendamento

class AgendamentoAdmin(admin.ModelAdmin):
    list_display = ['cliente', 'servico', 'data_hora', 'status', 'data_criacao']
    search_fields = ['cliente', 'servico']

admin.site.register(Agendamento, AgendamentoAdmin)