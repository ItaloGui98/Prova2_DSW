from django.urls import path

from .views import SignUpView, LoginUsuarioView, LogoutUsuarioView

urlpatterns = [
    path('cadastro/', SignUpView.as_view(), name='cadastro'),
    path('signup/', SignUpView.as_view(), name='signup'),
    path('login/', LoginUsuarioView.as_view(), name='login'),
    path('logout/', LogoutUsuarioView.as_view(), name='logout'),
]