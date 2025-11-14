from django.http import HttpResponse

def index(request):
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
			<p>Disfruta la aventura...</p>
		</body>
		</html>
	"""
	return HttpResponse(html)