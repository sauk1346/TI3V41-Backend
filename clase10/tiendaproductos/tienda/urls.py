from django.urls import path
from . import views

urlpatterns = [
    path("index/", views.index, name="index"),
    path("clientes/", views.ClienteListView.as_view(), name="clientes"),
    path("categorias/", views.CategoriaListView.as_view(), name="categorias"),
    path("productos/", views.ProductoListView.as_view(), name="productos"),
    
    path("cliente/<int:pk>", views.ClienteDetailView.as_view(), name="cliente-detail"),    
    path("producto/<int:pk>", views.ProductoDetailView.as_view(), name="producto-detail"),    
    path("categoria/<int:pk>", views.CategoriaDetailView.as_view(), name="categoria-detail"),
    
    path("productos/add/", views.ProductoCreateView.as_view(), name="producto-add"),
    path("productos/<int:pk>/update>/", views.ProductoUpdateView.as_view(), name="producto-update"),
    path("productos/<int:pk>/delete", views.ProductoDeleteView.as_view(), name="producto-delete"),
]