from django.contrib import admin
from .models import Cliente, Producto, Categoria

# Clase de definición de modelos relacionados
class ProductoInline(admin.TabularInline):
    model = Producto
    extra = 0

class ClienteAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'apellido', 'fecha_nac', 'edad', 'correo')
    fieldsets = (
        ('Identificación', {
            'fields': ('nombre', 'apellido')
        }),
        ('Información Adicional', {
            'fields': ('fecha_nac', 'edad', 'correo')
        }),
    )

class ProductoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'precio', 'stock', 'imagen', 'categoria')

class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre',)
    inlines = [ProductoInline]

# Register your models here.
admin.site.register(Cliente, ClienteAdmin)
admin.site.register(Producto, ProductoAdmin)
admin.site.register(Categoria, CategoriaAdmin)
