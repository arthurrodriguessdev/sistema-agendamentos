from django.urls import path
from agendamento.views import listar_agendamentos, CriarAgendamentosView, DeletarAgendamentosView, EditarAgendamentosView

urlpatterns = [
    path('listar', listar_agendamentos, name='listar_agendamentos_view'),
    path('agendar', CriarAgendamentosView.as_view(), name='criar_agendamentos_view'),
    path('deletar/<int:pk>', DeletarAgendamentosView.as_view(), name='deletar_agendamentos_view'),
    path('editar/<int:pk>', EditarAgendamentosView.as_view(), name='editar_agendamentos_view'),
]