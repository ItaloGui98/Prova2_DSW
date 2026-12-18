from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from .views import ProjetoListView, ProjetoDetailView, ProjetoCreateView, ProjetoUpdateView, ProjetoDeleteView

from . import views

app_name = "projetos"

urlpatterns = [
    path("", ProjetoListView.as_view(), name="index"),
    path("novo/", ProjetoCreateView.as_view(), name="novo"),
    path("<int:pk>/", ProjetoDetailView.as_view(), name="detalhe"),
    path("<int:pk>/editar/", ProjetoUpdateView.as_view(), name="editar"),
    path("<int:pk>/excluir/", ProjetoDeleteView.as_view(), name="excluir"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)