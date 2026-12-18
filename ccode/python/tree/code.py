import turtle
t = turtle.Turtle()
screen = turtle.Screen()
screen.setup(width=800,height=600)
t.pendown()
t.left(90)
t.left(90)
count = 2
while count != 0:
    t.forward(90)
    t.right(90)
    t.right(45)
    t.forward(128)
    t.left(90)
    t.left(45)
    count -= 1
t.right(180)
count = 2
t.right(45)
while count != 0:
    t.forward(128)
    t.right(90)
    t.right(45)
    t.forward(90)
    t.left(90)
    t.left(45)
    count -= 1
t.left(45)
t.forward(45)
t.right(90)
t.forward(45)
t.right(90)
t.forward(90)
t.right(90)
t.forward(45)
t.penup()
t.forward(10)
t.pendown()
screen.exitonclick()
