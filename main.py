"""
Examen Final - Programacion Web
Aplicacion Flask con un menu principal y dos ejercicios:
  - Ejercicio 1: calculo de compra de tarros de pintura con descuento segun edad.
  - Ejercicio 2: inicio de sesion con dos usuarios registrados (juan y pepe).
"""

from flask import Flask, render_template, request

app = Flask(__name__)

# Valor de cada tarro de pintura
PRECIO_TARRO = 9000

# Usuarios registrados: usuario -> (contrasena, rol)
USUARIOS = {
    "juan": ("admin", "Administrador"),
    "pepe": ("user", "Usuario"),
}


# ---------------------------------------------------------------------------
# Funciones de logica
# ---------------------------------------------------------------------------
def obtener_porcentaje_descuento(edad):
    """Devuelve el porcentaje de descuento segun la edad.
    - Menor de 18: sin descuento (0 %)
    - Entre 18 y 30 (ambos incluidos): 15 %
    - Mayor de 30: 25 %
    """
    if 18 <= edad <= 30:
        return 15
    elif edad > 30:
        return 25
    return 0


def calcular_compra(edad, cantidad):
    """Calcula el total sin descuento, el monto del descuento y el total a pagar."""
    total_sin_descuento = cantidad * PRECIO_TARRO
    porcentaje = obtener_porcentaje_descuento(edad)
    descuento = total_sin_descuento * porcentaje / 100
    total_a_pagar = total_sin_descuento - descuento
    return total_sin_descuento, porcentaje, descuento, total_a_pagar


def verificar_usuario(nombre, contrasena):
    """Devuelve el mensaje de bienvenida si los datos son correctos."""
    if nombre in USUARIOS and USUARIOS[nombre][0] == contrasena:
        rol = USUARIOS[nombre][1]
        return f"Bienvenido {rol} {nombre}", True
    return "Usuario o contraseña incorrectos", False


def formato_pesos(valor):
    """Formatea un numero como pesos chilenos: 90000 -> $90.000"""
    return "$" + f"{round(valor):,}".replace(",", ".")


# ---------------------------------------------------------------------------
# Rutas
# ---------------------------------------------------------------------------
@app.route("/")
def index():
    """Menu principal con los dos botones."""
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    error = None
    datos = {"nombre": "", "edad": "", "cantidad": ""}

    if request.method == "POST":
        datos = {campo: request.form.get(campo, "").strip() for campo in datos}
        try:
            nombre = datos["nombre"]
            edad = int(datos["edad"])
            cantidad = int(datos["cantidad"])

            if nombre == "":
                error = "Debes ingresar tu nombre."
            elif edad < 0 or edad > 120:
                error = "Ingresa una edad válida."
            elif cantidad < 1:
                error = "La cantidad de tarros debe ser al menos 1."
            else:
                total, porcentaje, descuento, total_pagar = calcular_compra(edad, cantidad)
                resultado = {
                    "nombre": nombre,
                    "total": formato_pesos(total),
                    "porcentaje": porcentaje,
                    "descuento": formato_pesos(descuento),
                    "total_pagar": formato_pesos(total_pagar),
                }
        except ValueError:
            error = "La edad y la cantidad deben ser números enteros."

    return render_template("ejercicio1.html", resultado=resultado, error=error, datos=datos)


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None
    correcto = False
    nombre = ""

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        contrasena = request.form.get("contrasena", "")
        mensaje, correcto = verificar_usuario(nombre, contrasena)

    return render_template("ejercicio2.html", mensaje=mensaje, correcto=correcto, nombre=nombre)


@app.errorhandler(404)
def pagina_no_encontrada(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
