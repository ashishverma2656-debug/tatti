import turtle
import math
import random

# Screen setup
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Heart String Art")

# Turtle setup
t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.pensize(1)

colors = [
    "red", "blue", "lime", "yellow",
    "cyan", "magenta", "orange",
    "pink", "white", "purple"
]

# Draw the heart
for i in range(120):
    t.penup()
    t.goto(0, 40)

    angle = i * (2 * math.pi) / 120

    x = 16 * (math.sin(angle) ** 3) * 15
    y = (
        13 * math.cos(angle)
        - 5 * math.cos(2 * angle)
        - 2 * math.cos(3 * angle)
        - math.cos(4 * angle)
    ) * 15

    t.color(random.choice(colors))
    t.pendown()
    t.goto(x, y)

    # Draw a small star
    for _ in range(8):
        t.forward(6)
        t.backward(6)
        t.right(45)

turtle.done()