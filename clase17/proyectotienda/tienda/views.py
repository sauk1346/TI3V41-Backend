from django.shortcuts import render
from .models import Cliente, Producto, Categoria, Contacto
from django.views import generic
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .forms import FormularioContacto
from django.http import HttpResponseRedirect
from django.core.mail import send_mail, BadHeaderError
from django.contrib import messages
 
# Create your views here.
def index(request):
    #Genración de contadores.
    cant_clientes = Cliente.objects.all().count()
    cant_productos = Producto.objects.all().count()
    cant_categorias = Categoria.objects.all().count()
    contexto = {'cant_clientes': cant_clientes,
                'cant_productos': cant_productos,
                'cant_categorias': cant_categorias}
    return render(request, 'tienda/index.html', contexto)

# Vistas basadas en clases
class ClienteListView(generic.ListView):
    model = Cliente

class ProductoListView(generic.ListView):
    model = Producto
    # Cantidad de productos por página
    paginate_by = 0

class CategoriaListView(generic.ListView):
    model = Categoria

# Vistas basadas en clase (Detalle)
class ClienteDetailView(generic.DetailView):
    model = Cliente

class ProductoDetailView(generic.DetailView):
    model = Producto

class CategoriaDetailView(generic.DetailView):
    model = Categoria

# Vistas de edición genérica
class ProductoCreateView(CreateView):
    model = Producto
    fields = '__all__'
    initial = { 'stock' : 0 }
     # Se usa el template producto_form.html
      
class ProductoUpdateView(UpdateView):
    model = Producto
    fields = ['nombre', 'precio', 'stock', 'imagen', 'categoria']
    # Se usa el template con nombre: producto_update_form.html
    template_name_suffix = '_update_form'
    
class ProductoDeleteView(DeleteView):
    model = Producto
    #Indicar dónde ir cuando la eliminación se realizar
    # correctamente
    success_url = reverse_lazy('productos')
    
# Vistas para manejo de formularios
def gracias(request):
    return render(request, 'tienda/gracias.html')

def formcontacto(request):
    if request.method == 'POST':
        #Se crea el objeto del formulario con los datos ingresados.
        form = FormularioContacto(request.POST)
        #Obtener info del formulario y procesarla.
        #Lista "cleaned_data" permite trabajr con los campos del form.
        if form.is_valid():
            asuntof = form.cleaned_data['asunto']
            emailf = form.cleaned_data['email']
            mensajef = form.cleaned_data['mensaje']
            cc_amif = form.cleaned_data['cc_ami']
            #Se configura el correo desde el que se envía.
            emailempresa = 'miempresa@gmail.cl'
            #Se agrega una list de destinatarios.
            destinatarios = ['contactoempresa@gmail.cl']
            
            if cc_amif :
                destinatarios.append(emailf)
            try:
                # Se envía el correo
                # fail_silently=False, permite que la función lance
                # una excepción si el correo falla.
                send_mail(asuntof,mensajef,emailempresa,destinatarios,
                         fail_silently=False)
                # Guardar información del contacto.
                contacto = Contacto(email=emailf, 
                                    asunto=asuntof, 
                                    mensaje=mensajef, 
                                    cc_ami=cc_amif)
                contacto.save() # Guardo el objeto en el modelo.
                #Se redirecciona a la página de agradecimientos.
                return HttpResponseRedirect('/tienda/gracias')
            except BadHeaderError:
                messages.error(request, "Encabezado inválido en el correo.")
            except Exception as e:
                messages.error(request, f"Error al enviar el correo. {e}")
    else:
        form = FormularioContacto()
    return render(request, 'tienda/formcontacto.html', {'form':form})