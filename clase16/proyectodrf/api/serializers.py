from rest_framework import serializers
from .models import Proyecto

class ProyectoSerializers(serializers.ModelSerializer):
    # Permite definir una representación en formato JSON para
    # nuestra api
    class Meta:
        model = Proyecto
        fields = ['id', 'titulo', 'descripcion', 'tecnologia', 'fecha_creacion']
        read_only_fields = ('fecha_creacion',) #tupla
        