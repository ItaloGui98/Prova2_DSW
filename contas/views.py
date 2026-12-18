from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.views.generic import CreateView


class SignUpView(CreateView):
    form_class = UserCreationForm
    template_name = 'contas/signup.html'
    success_url = reverse_lazy('login')

CadastroUsuarioView = SignUpView


class LoginUsuarioView(LoginView):
    template_name = 'contas/login.html'
    success_url = reverse_lazy('projetos:index')


class LogoutUsuarioView(LogoutView):
    next_page = reverse_lazy('projetos:index')