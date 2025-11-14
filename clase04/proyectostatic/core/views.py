from django.shortcuts import render
from datetime import datetime

def index(request):
    fecha = datetime.now().strftime("%Y")
    contexto = {'annio': fecha}
    return render(request, 'core/index.html', contexto)

def talleres(request):
    fecha = datetime.now().strftime("%Y")
    talleres = [
        {
            "id": "1",
            "contenidos": {
                "cabecera": "Taller de Caricaturas",
                "descripcion": """Este taller es ideal para la gente que quiere desarrollar
                su potencial artístico, desarrollando historias en caricaturas, utilizando
                técnicas avanzadas de dibujos.""",
                "imagen":"gato_cosmico.jpg",
            }
        },
        {
            "id": "2",
            "contenidos": {
                "cabecera": "Taller de Cocina",
                "descripcion": """Este taller es ideal para la gente que buscar mejorar
                sus técnicas culinarias, desarrollando al máximo el placer de cocinar.""",
                "imagen":"taller_cocina.png",
            }
        },
        {
            "id": "3",
            "contenidos": {
                "cabecera": "Taller de Baile",
                "descripcion": """Este taller es ideal para la gente que está 
                estresada y quiere relajarse disfrutando de la música
                y la buena compañía de un grupo de personas.""",
                "imagen":"taller_baile.png",
            }
        },
    ]
    contexto = {
        'annio': fecha,
        'talleres': talleres
    }
    return render(request, 'core/talleres.html', contexto)