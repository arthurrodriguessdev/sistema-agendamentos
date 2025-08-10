from django.contrib import admin
from servicos.models import Servico

class ServicoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'duracao', 'valor']
    search_fields = ['nome']

admin.site.register(Servico, ServicoAdmin)
