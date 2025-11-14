from django.http import HttpResponse
from datetime import datetime

def index(request, nombre, apellido):
	fecha = datetime.now()
 
	html = """
		<!DOCTYPE html>
		<html lang="en">
		<head>
		    <meta charset="UTF-8">
		    <meta name="viewport" content="width=device-width, initial-scale=1.0">
		    <title>Document</title>
		</head>
		<body>
			<h1>Bienvenido al mundo de Django</h1>
			<p>Fecha: %s </p>
			<p>Bienvenid@: %s %s</p>
			<p>Disfruta la aventura...</p>
		</body> 
		</html>
	""" %(fecha, nombre, apellido)
	return HttpResponse(html)

def contacto(request):
	html = """
		<!DOCTYPE html>
		<html lang="en">
		<head>
		    <meta charset="UTF-8">
		    <meta name="viewport" content="width=device-width, initial-scale=1.0">
		    <title>Document</title>
		</head>
		<body>
			<form>
				<label>Nombre:</label>
				<input type="text" name="nombre" />
				<input type="submit" value="enviar" />
			</form>
		</body>
		</html>
	"""
	return HttpResponse(html)

def muestra_fecha(request):
	fecha = datetime.now()
	html = """
		<!DOCTYPE html>
		<html>
			<head>
				<title>Página Dinámica</title>
			</head>
			<body>
				<h1>Despliegue de Información Dinámica</h1>
				<p>Fecha: %s</p>
			</body>
		</html>
	""" %fecha
	return HttpResponse(html)

def te_saludo(request, nombre):
	html = """
		<!DOCTYPE html>
		<html>
			<head>
				<title>Primera Web</title>
			</head>
			<body>
				<h1>Iniciando en HTML</h1>
				<p>Esta es mi primera web... que emoción.</p>
				<p>Felicitaciones %s </p>
			</body>
		</html>
	""" %nombre
	return HttpResponse(html)