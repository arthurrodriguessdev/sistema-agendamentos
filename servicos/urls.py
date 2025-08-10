from django.urls import path
from servicos.views import ListarServicoView, CriarServicoView, DeletarServicoView

urlpatterns = [
    path('listar', ListarServicoView.as_view(), name='listar_servicos_view'),
    path('cadastrar', CriarServicoView.as_view(), name='criar_servicos_view'),
    path('deletar/<int:pk>', DeletarServicoView.as_view(), name='deletar_servicos_view'),
]