from django.contrib import admin
from .models import Cliente, Producto, Categoria, Contacto

# Clase de definición de modelos relacionados.
class ProductoInline(admin.TabularInline):
    model = Producto
    # Cantidad extra de registros en blanco.
    extra = 0

class ClienteAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'apellido', 'fecha_nac', 'edad', 'correo')
    list_filter = ('apellido', 'fecha_nac')
    fieldsets = (
        ('identificación', {
            'fields' : ('nombre', 'apellido')    
        }),
        ('Información Adicional', {
            'fields' : ('fecha_nac', 'edad','correo')    
        }),
    )

class ProductoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'precio', 'stock', 'imagen', 'categoria')
    list_filter = ('nombre',)

class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre')
    inlines = [ProductoInline]

class ContactoAdmin(admin.ModelAdmin):
    list_display = ('id', 'email', 'asunto', 'mensaje', 'cc_ami')
    list_filter = ('email',)

# Register your models here.
admin.site.register(Cliente, ClienteAdmin)
admin.site.register(Producto, ProductoAdmin)
admin.site.register(Categoria, CategoriaAdmin)
admin.site.register(Contacto, ContactoAdmin)
