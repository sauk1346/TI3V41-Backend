from django.shortcuts import render
from datetime import datetime

def index(request):
    fecha = datetime.now().strftime("%Y")
    contexto = {'annio': fecha}
    return render(request, 'core/index.html', contexto)