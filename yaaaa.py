import turtle

turtle.speed(3)
turtle.bgcolor("black")
turtle.color("red", "pink")
turtle.pensize(3)

turtle.begin_fill()
turtle.left(140)
turtle.forward(111.65)

for i in range(200):
    turtle.right(1)
    turtle.forward(1)

turtle.left(120)

turtle.speed(1)

for i in range(200):
    turtle.right(1)
    turtle.forward(1)

turtle.forward(111.65)
turtle.end_fill()

turtle.hideturtle()
turtle.done()
