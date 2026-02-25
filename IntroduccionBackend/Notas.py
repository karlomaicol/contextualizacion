## Importamos flask
from flask import Flask
from flask_cors import CORS 
app = Flask(__name__)
CORS(app) 

## Definimos la ruta principal
@app.route("/")
def HolaFlask():
    return "<h1>¡Hola Flask!</h1> <hr>"

@app.route("/notas")
@app.route("/notas/<float:nota1>/<float:nota2>/<float:nota3>")
def notas(nota1=0, nota2=0, nota3=0):
    resultado = (nota1 * 30 + nota2 * 30 + nota3 * 40) / 100
    return f"<h1>El resultado promedio es: {resultado}</h1><hr>"