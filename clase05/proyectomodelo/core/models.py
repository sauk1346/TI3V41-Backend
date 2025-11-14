from django.db import models

class Person(models.Model):
    nombre = models.CharField(max_length=50, help_text="Indica tus 2 nombres")
    apellido = models.CharField(max_length=50, help_text="Indica tus 2 apellidos")
    edad = models.IntegerField(help_text="Indica tu edad")
    email = models.EmailField(null=True, blank=True, help_text="Ingresa tu correo")
    
    class Meta:
        db_table = 'Persona'
        # Modificar el nombre del modelo en el admin
        verbose_name = 'Persona'
        verbose_name_plural = 'Personas'

    def __str__(self):
        return f"{self.nombre} {self.apellido}"
