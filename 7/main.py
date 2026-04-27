# Importa todas las funciones del módulo turtle (para gráficos)
from turtle import *

# Importa colorsys para trabajar con colores en formato HSV
import colorsys as cs

# Acelera el dibujo (cuanto mayor el número, más rápido)
tracer(300)

# Establece el fondo en color negro
bgcolor('black')

# Oculta la tortuga (cursor) para que no se vea durante el dibujo
hideturtle()

# Define el grosor de la línea
pensize(3)

# Valor inicial del tono (Hue) para los colores
h = 0.5

# Bucle que se ejecuta 400 veces para crear el diseño
for i in range(400):

    # Convierte el color de HSV a RGB y lo aplica
    color(cs.hsv_to_rgb(h, 1, 1))
    
    # Incrementa el tono para cambiar el color progresivamente
    h += 0.10

    # Gira 50 grados a la izquierda
    left(50)

    # Avanza una distancia proporcional a i
    forward(i * 0.5)

    # Gira 70 grados a la derecha
    right(70)

    # Dibuja un arco (parte de un círculo) de 90 grados
    circle(i * 0.5, 90)

    # Gira 190 grados a la izquierda
    left(190)

    # Dibuja otro arco en sentido contrario (-90 grados)
    circle(i * 0.5, -90)

    # Retrocede un poco (para crear efecto de patrón)
    backward(i * 0.4)

# Mantiene la ventana abierta al final
done()