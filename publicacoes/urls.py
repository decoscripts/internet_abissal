from django.urls import path
from django.views.generic import TemplateView
from . import views

urlpatterns = [
    # ----- Site público ----
    path("", views.home, name="home"),
    path("post/<int:pk>/", views.detalhe, name="detalhe"),
    # Páginas fixas (apenas exibem um template)
    path("sobre-site/",
         TemplateView.as_view(template_name="sobre-site.html"),
         name="sobre_site"),
    path("glossario/",
         TemplateView.as_view(template_name="glossario.html"),
         name="glossario"),
    path("fontes/",
         TemplateView.as_view(template_name="fontes.html"),
         name="fontes"),
    path("camadas/",
         TemplateView.as_view(template_name="camadas.html"),
         name="camadas"),
    path("camadas/<int:numero>/", views.pagina_camada, name="camada"),
    # ----- Painel (digite /painel/ no navegador; sem link público) ----
    path("painel/", views.painel, name="painel"),
    path("painel/novo/", views.nova, name="nova"),
    path("painel/<int:pk>/editar/", views.editar, name="editar"),
    path("painel/<int:pk>/excluir/", views.excluir, name="excluir"),
]