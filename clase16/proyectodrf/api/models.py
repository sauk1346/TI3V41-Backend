from django.db import models

class Proyecto(models.Model):
    titulo = models.CharField(max_length=100, null=False, blank=True)
    descripcion = models.CharField(max_length=200, null=False, blank=True)
    tecnologia = models.CharField(max_length=100)
    fecha_creacion = models.DateTimeField(auto_now=True)

