from .models import Proyecto
from rest_framework import viewsets, permissions
from .serializers import ProyectoSerializers

# Permite establecer quién y cómo se visualizará 
# la información de nuestra API
class ProyectoViewSet(viewsets.ModelViewSet):
    
    # Se define el grupo de datos a disponibilizar
    queryset = Proyecto.objects.all()
    
    # Se definen permisos de acceso
    permission_classes = [permissions.AllowAny]
    
    # Qué serializador se utilizará
    serializer_class = ProyectoSerializers
     
    