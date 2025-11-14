from django.urls import path
from . import views

urlpatterns = [
    path("index/", views.index, name="index"),
    path("talleres/", views.talleres, name="talleres"),
]
