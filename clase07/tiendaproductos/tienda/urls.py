from django.urls import path
from . import views

urlpatterns = [
    path("index/", views.index, name="index"),
    path("clientes/", views.ClienteListView.as_view(), name="clientes"),
    path("categorias/", views.CategoriaListView.as_view(), name="categorias"),
    path("productos/", views.ProductoListView.as_view(), name="productos"),
]
