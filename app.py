from flask import Flask,render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/proceso', methods = ['POST'])
def proceso():
    #Nombre del usuario
    nombre = request.form.get('nombre')
    #Lista de tareas
    lenguajes = request.form.getlist('lenguajes')

    return render_template('salida.html',nombre = nombre, lenguajes = lenguajes)

    
if __name__ == '__main__':
    app.run(debug=True)

