from django.db import models

# Create your models here.
class Cliente(models.Model):
    nombre = models.CharField(max_length=100, help_text="Ingresa tus nombres")
    apellido = models.CharField(max_length=100, help_text="Ingresa tus apellido")
    fecha_nac = models.DateField(null=True, blank=True, help_text="Ingresa tu fecha de nacimiento")
    edad = models.IntegerField(null=True, blank=True, help_text="Ingresa tu edad")
    correo = models.EmailField(null=True, blank=True, help_text="Ingresa tu correo")
    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class Producto(models.Model):
    nombre = models.CharField(max_length=100, help_text="Nombre del producto")
    precio = models.IntegerField(null=True, blank=True, help_text="Precio del producto")
    stock = models.IntegerField(null=True, blank=True, help_text="Cantidad en stock del producto")
    categoria = models.ForeignKey('Categoria', on_delete=models.SET_NULL, null=True)
    def __str__(self):
        return f"{self.nombre}"

class Categoria(models.Model):
    nombre = models.CharField(max_length=100, help_text="Categoría del producto")
    def __str__(self):
        return f"{self.nombre}"
