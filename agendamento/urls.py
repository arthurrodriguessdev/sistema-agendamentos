from django.urls import path
from agendamento.views import ListarAgendamentos, CriarAgendamentosView

urlpatterns = [
    path('listar', ListarAgendamentos.as_view(), name='listar_agendamentos_view'),
    path('agendar', CriarAgendamentosView.as_view(), name='criar_agendamentos_view'),
]