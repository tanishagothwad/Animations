
import turtle
import math

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("I Love You Heart")

pen = turtle.Turtle()
pen.hideturtle()
pen.penup()
pen.color("#ffb6c1")
pen.speed(0)

for scale in range(11, 17):
    for i in range(120):
        t = i * math.tau / 120

        x = 16 * math.sin(t) ** 3
        y = (13 * math.cos(t) - 5 * math.cos(2 * t)
             - 2 * math.cos(3 * t) - math.cos(4 * t))

        pen.goto(x * scale, y * scale)

        pen.write("I love you", align="center",
                  font=("Arial", 8, "bold"))

turtle.done()

