# Examen Final – Programación Web (Flask)

Aplicación web en Python con Flask que tiene un menú principal con dos botones:

- **Ejercicio 1 – Cálculo de compras:** recibe nombre, edad y cantidad de tarros de pintura ($9.000 c/u). Aplica descuento según la edad:
  - Menor de 18 años: sin descuento.
  - Entre 18 y 30 años (inclusive): 15 %.
  - Mayor de 30 años: 25 %.

  Muestra el nombre del cliente, el total sin descuento, el descuento y el total a pagar.
- **Ejercicio 2 – Inicio de sesión:** valida dos usuarios registrados:
  - `juan` / `admin` → "Bienvenido Administrador juan"
  - `pepe` / `user` → "Bienvenido Usuario pepe"
  - Datos incorrectos → "Usuario o contraseña incorrectos"

## Estructura del proyecto

```
├── main.py               # Rutas y lógica en Python
├── requirements.txt      # Dependencias
├── static/
│   └── css/
│       └── estilos.css   # Estilos cargados en base.html
└── templates/
    ├── base.html         # Plantilla base con bloques
    ├── index.html        # Menú principal
    ├── ejercicio1.html   # Cálculo de compras
    ├── ejercicio2.html   # Inicio de sesión
    └── 404.html          # Página de error
```

## Cómo ejecutar (Windows)

```bash
py -m pip install -r requirements.txt
py main.py
```

Luego abrir en el navegador: http://127.0.0.1:5000
