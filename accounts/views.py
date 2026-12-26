from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.views.generic import CreateView

from .forms import RegistrationForm


class RegistrationView(CreateView):
    form_class = RegistrationForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('accounts:login')


class UserLoginView(LoginView):
    template_name = 'accounts/login.html'
    next_page = 'posts:index'


class UserLogoutView(LogoutView):
    next_page = 'accounts:login'


