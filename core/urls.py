from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('contas/', include('usuarios.urls')),
    path('cliente/', include('clientes.urls')),
    path('servicos/', include('servicos.urls')),
    path('agendamentos/', include('agendamento.urls')),
    path('', include('home.urls')),
]
