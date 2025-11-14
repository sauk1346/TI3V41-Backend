from django.contrib import admin
from .models import Person

# Clase para la definición de los modelos
class PersonAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'nombre',
        'apellido',
        'edad',
        'email'
    )
    list_filter = (
        'apellido',
    )
    fieldsets= (
        ('Datos Personales', {'fields': ('nombre', 'apellido')}),
        ('Datos Adicionales', {'fields': ('edad','email')}),
    )

# Register your models here.
admin.site.register(Person, PersonAdmin)