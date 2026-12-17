import turtle
screen = turtle.Screen()
screen.setup(width=800,height=600)
t = turtle.Turtle()
count = 0
t.pendown()
t.speed(0)
squares = 9
while squares != 0:
    count = 0
    while count != 72:
        t.forward(5)
        t.right(10)
        count += 1
    squares -= 1
    t.right(45)
count = 0
turtle.exitonclick()
