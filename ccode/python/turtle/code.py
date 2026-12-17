import turtle
import math
screen = turtle.Screen()
screen.setup(width=800,height=600)
t = turtle.Turtle()
t.hideturtle()
count = 0
t.pendown()
t.speed(0)
squares = 9
while squares != 0:
    count = 0
    while count != 36:
        t.forward(10)
        t.right(10)
        count += 1
    squares -= 1
    t.right(45)
count = 0
turtle.exitonclick()
pi = math.pi
print("pi is: " + str(pi))
