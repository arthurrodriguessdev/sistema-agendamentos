from django.contrib import admin
from clientes.models import Cliente

class ClienteAdmin(admin.ModelAdmin):
    list_display = ['nome', 'telefone', 'email']
    search_fields = ['nome']

admin.site.register(Cliente, ClienteAdmin)
