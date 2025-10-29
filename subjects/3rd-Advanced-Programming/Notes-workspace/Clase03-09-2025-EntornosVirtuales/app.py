
# Estas librerías me permiten convertir mi PC en un servidor web
from flask import Flask
from flask_restful import Resource, Api

# Estamos creando una instancia/objeto de flask
app = Flask(__name__)
# El objeto "app" es el que me va a permitir manejar el servidor

# Y una instancia/objeto de API(flask_restful)
api = Api(app)
# Me va a permitir controlar los recursos que voy a exponer en mi servidor

# - Creamos un recurso
# Cualquier cosa a la que un usuario pueda acceder es un recurso
class HelloWorld(Resource):
    def get(self):
        return {'hello': 'world'}

class InicioDeSesion(Resource):
    def get(self):
        return 'Hola, estamos construyendo un inicio de Sesión'

# Todo recurso que se cree, va a estar representado por una clase
# Todo recurso que se cree, debe tener una dirección (ruta) => /

# Esta es la ruta para acceder
api.add_resource(HelloWorld, '/')
api.add_resource(InicioDeSesion, '/login') # de line 20

# Levantamos el servidor
app.run(debug=True, port=8000)
# debug=True -> Indica que cada que haga un cambio en el código, el servidor se reinicia automáticamente
# port=8000 -> puerto en el va a correr el servidor