from flask import Flask, render_template, request

app = Flask(__name__)

# Página principal
@app.route('/')
def inicio():
    return render_template('index.html')

# Ejercicio 1
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    resultado = None

    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        tarros = int(request.form['tarros'])

        valor_tarros = tarros * 9000

        # Descuentos
        if edad >= 18 and edad <= 30:
            descuento = 0.15
        elif edad > 30:
            descuento = 0.25
        else:
            descuento = 0

        total_descuento = valor_tarros * descuento
        total_pagar = valor_tarros - total_descuento

        resultado = {
            'nombre': nombre,
            'total': valor_tarros,
            'descuento': total_descuento,
            'pagar': total_pagar
        }

    return render_template('ejercicio1.html', resultado=resultado)

# Ejercicio 2
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mensaje = ""

    if request.method == 'POST':
        usuario = request.form['usuario']
        password = request.form['password']

        if usuario == "juan" and password == "admin":
            mensaje = "Bienvenido administrador juan"

        elif usuario == "pepe" and password == "user":
            mensaje = "Bienvenido usuario pepe"

        else:
            mensaje = "Usuario o contraseña incorrectos"

    return render_template('ejercicio2.html', mensaje=mensaje)

if __name__ == '__main__':
    app.run(debug=True)