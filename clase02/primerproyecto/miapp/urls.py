from django.urls import path
from . import views

urlpatterns = [
    path("index/<str:nombre>/<str:apellido>", views.index),
    path("contacto/", views.contacto),
    path("muestra_fecha/", views.muestra_fecha),
    path("te_saludo/<str:nombre>/", views.te_saludo)
]