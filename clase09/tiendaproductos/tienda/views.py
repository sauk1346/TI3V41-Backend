from django.shortcuts import render
from .models import Cliente, Producto, Categoria
from django.views import generic

def index(request):
    # Generación de contadores
    cant_clientes = Cliente.objects.all().count()
    cant_productos = Producto.objects.all().count()
    cant_categorias = Categoria.objects.all().count()

    contexto = {
        'cant_clientes': cant_clientes,
        'cant_productos': cant_productos,
        'cant_categorias': cant_categorias
    }
    return render(request, 'tienda/index.html', contexto)

# Vistas genéricas de lista
class ClienteListView(generic.ListView):
    model = Cliente

class ProductoListView(generic.ListView):
    model = Producto
    
    # Cantidad de productos por página
    paginate_by = 3
    
class CategoriaListView(generic.ListView):
    model = Categoria
    
# Vistas genéricas de detalle
class ClienteDetailView(generic.DetailView):
    model = Cliente

class ProductoDetailView(generic.DetailView):
    model = Producto
    
class CategoriaDetailView(generic.DetailView):
    model = Categoria 