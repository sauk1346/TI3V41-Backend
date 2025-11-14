from django.shortcuts import render
from datetime import datetime

def info(request):
    fecha = datetime.now()
    annio = fecha.strftime("%Y") # año en 4 dígitos
    
    #diccionario con info del usuario
    usuario = {
        "nombre":"Rosita",
        "apellido": "Rojas",
        "edad": 27,
        "hobbies": [
            "Natación",
            "Lectura",
            "Música"
        ]
    }
    # Información que se le entrega al template
    contexto = {
        "fecha": fecha,
        "annio": annio,
        "usuario": usuario

    }
    return render(request, 'miapp/info.html', contexto)