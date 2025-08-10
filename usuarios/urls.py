from django.urls import path
from usuarios.views import LoginView, logout_view

urlpatterns = [
    path('login', LoginView.as_view(), name='login_view'),
    path('logout', logout_view, name='logout_view'),
]