from django.urls import path
from relatorios.views import exibir_relatorio

urlpatterns = [
    path('api/relatorio/', exibir_relatorio, name='relatorio')
]