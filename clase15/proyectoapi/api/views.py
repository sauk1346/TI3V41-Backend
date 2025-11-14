from django.shortcuts import render
from .service import get_users

# Create your views here.
def index(request):
    return render(request, 'api/index.html')

def usuarios(request):
    params = {
        'page':'2'
    }
    context = {
        'usuarios': get_users(params)
    }
    return render(request, 'api/usuarios.html', context)