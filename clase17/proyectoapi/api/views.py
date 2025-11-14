from django.shortcuts import render
from .service import get_users, get_proyectos

# Create your views here.
def index(request):
    return render(request, 'api/index.html')

def usuarios(request):
    params = { 'page':'2' }
    context = { 'usuarios': get_users(params) }
    return render(request, 'api/usuarios.html', context)

def proyectos(request):
    params = {}
    context = { 'proyectos': get_proyectos(params) }
    return render(request, 'api/proyectos.html', context)