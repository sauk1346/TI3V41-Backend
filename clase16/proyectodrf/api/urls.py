from rest_framework import routers
from django.urls import path, include
from .api import ProyectoViewSet

# Crear rutas CRUD a través de routers
router = routers.DefaultRouter()

# Registro del path para ejecutar las acciones
# GET, POST, PUT, PATCH, DELETE, etc
router.register('api/proyectos', ProyectoViewSet, 'proyectos')

urlpatterns = [
    path("", include(router.urls)),
]