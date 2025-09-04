from django.urls import path
from servicos.views import listar_servicos, CriarServicoView, DeletarServicoView, EditarServicoView

urlpatterns = [
    path('listar', listar_servicos, name='listar_servicos_view'),
    path('cadastrar', CriarServicoView.as_view(), name='criar_servicos_view'),
    path('deletar/<int:pk>', DeletarServicoView.as_view(), name='deletar_servicos_view'),
    path('editar/<int:pk>', EditarServicoView.as_view(), name='editar_servicos_view'),
]