import requests

def get_users(params={}):
    try:
        # Se define el endpoint o URL a consumir
        url = "https://reqres.in/api/users"
        
        # Consumir la API
        respuesta = requests.get(url, params=params)
        
        #Se realiza check del código de status de HTTP (200)
        if respuesta.status_code == 200:
            return respuesta.json().get('data')
        else:
            return ''
        
    except requests.exceptions.RequestExceptions as e:
        return f"Error: {e}"

def get_proyectos(params={}):
    try:
        # Se define el endpoint o URL a consumir
        url = "http://localhost:8001/api/proyectos"
        
        # Consumir la API
        respuesta = requests.get(url, params=params)
        
        #Se realiza check del código de status de HTTP (200)
        if respuesta.status_code == 200:
            return respuesta.json()
        else:
            return ''
        
    except requests.exceptions.RequestExceptions as e:
        return f"Error: {e}"
 