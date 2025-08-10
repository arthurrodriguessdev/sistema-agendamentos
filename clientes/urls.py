from django.urls import path
from clientes.views import CriarCliente, ListarClientes, EditarCliente, DeletarCliente

urlpatterns = [
    path('cadastro', CriarCliente.as_view(), name='cadastro_cliente_view'),
    path('listar', ListarClientes.as_view(), name='list_cliente_view'),
    path('editar/<int:pk>',EditarCliente.as_view(), name='edit_cliente_view'),
    path('deletar/<int:pk>', DeletarCliente.as_view(), name='delete_cliente_view')
]