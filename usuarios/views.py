from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.views import View
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from usuarios.forms import EditAuthenticationForm

class LoginView(View):
    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')

        usuario_entrar = authenticate(request, username=username, password=password)

        if usuario_entrar:
            login(request, usuario_entrar)
            return redirect('list_cliente_view')

        else:
            messages.error(request, 'Usuário ou senha inválidos.')
            return redirect('login_view')
            

    def get(self, request):
        form = EditAuthenticationForm()
        return render(request, 'usuarios/login.html', {'form': form})
    

def logout_view(request):
    logout(request)
    return redirect('login_view')
    

