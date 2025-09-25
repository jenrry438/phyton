import turtle

# Configuración de la ventana
turtle.bgcolor("black")
turtle.speed(0)
turtle.colormode(255)

# Crear la tortuga
flor = turtle.Turtle()
flor.hideturtle()
flor.speed(0)
flor.pensize(2)

# Colores para los pétalos
colores = ["#FF69B4", "#FF1493", "#FF4500", "#FFA500", "#FFD700"]

# Dibujar los pétalos
for i in range(36):
    flor.color(colores[i % len(colores)])
    flor.circle(120, 60)   # círculo parcial (arco)
    flor.left(120)
    flor.circle(120, 60)
    flor.left(10)          # girar para el siguiente pétalo

# Dibujar el centro de la flor
flor.penup()
flor.goto(0, -40 )
flor.pendown()
flor.color("yellow")
flor.begin_fill()
flor.circle(40)
flor.end_fill()

# Mensaje de regalo
flor.penup()
flor.goto(0, -200)
flor.pendown()
flor.color("white")
flor.write("¡Para ti, con cariño! 🌸", align="center", font=("Arial", 18, "bold"))

turtle.done()