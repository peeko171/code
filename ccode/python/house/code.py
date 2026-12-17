import turtle
t = turtle.Turtle()
screen = turtle.Screen()
screen.setup(width=800,height=600)
count = 6
t.hideturtle()
t.right(90)
while count != 0:
    t.right(90)
    t.forward(90)
    count -= 1
t.right(45)
t.forward(64)
t.right(90)
t.forward(64)
t.left(45)
t.penup()
t.forward(90)
t.pendown()
count = 6
t.hideturtle()
t.right(90)
while count != 0:
    t.right(90)
    t.forward(90)
    count -= 1
t.right(45)
t.forward(64)
t.right(90)
t.forward(64)
t.left(45)
screen.exitonclick()
