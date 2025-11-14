from django.db import models
from django.urls import reverse

# Create your models here.
class Cliente(models.Model):
    nombre = models.CharField(max_length=100, help_text="Ingresa tus nombres")
    apellido = models.CharField(max_length=100, help_text="Ingresa tus apellido")
    fecha_nac = models.DateField(null=True, blank=True, help_text="Ingresa tu fecha de nacimiento")
    edad = models.IntegerField(null=True, blank=True, help_text="Ingresa tu edad")
    correo = models.EmailField(null=True, blank=True, help_text="Ingresa tu correo")
    
    def __str__(self):
        return f"{self.nombre} {self.apellido}"

    def get_absolute_url(self):
        return reverse("cliente-detail", args=[str(self.id)])
    
class Producto(models.Model):
    nombre = models.CharField(max_length=100, help_text="Nombre del producto")
    precio = models.IntegerField(null=True, blank=True, help_text="Precio del producto")
    stock = models.IntegerField(null=True, blank=True, help_text="Cantidad en stock del producto")
    imagen = models.ImageField(upload_to='productos', null=True)
    categoria = models.ForeignKey('Categoria', on_delete=models.SET_NULL, null=True)
    
    def __str__(self):
        return f"{self.nombre}"
    
    def get_absolute_url(self):
        return reverse("producto-detail", args=[str(self.id)])

class Categoria(models.Model):
    nombre = models.CharField(max_length=100, help_text="Categoría del producto")
    
    def __str__(self):
        return f"{self.nombre}"
    
    def get_absolute_url(self):
        return reverse("categoria-detail", args=[str(self.id)])
