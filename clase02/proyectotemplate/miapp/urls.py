from . import views
from django.urls import path

urlpatterns = [
    path("info/", views.info),
]
