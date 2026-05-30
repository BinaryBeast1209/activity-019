import turtle

t = turtle.Turtle()

# Set background screen color
screen = turtle.Screen()
screen.bgcolor("light blue")

# Draw equilateral triangle
t.fillcolor('red')
t.begin_fill()
for _ in range(3):
    t.forward(100)
    t.left(120)
t.end_fill()

t.penup()
t.goto(-150, 0)
t.pendown()

# Draw rectangle
t.fillcolor('green')
t.begin_fill()
for _ in range(2):
    t.forward(100)
    t.left(90)
    t.forward(50)
    t.left(90)
t.end_fill()

t.penup()
t.goto(50, -100)
t.pendown()

# Draw hexagon
t.fillcolor('yellow')
t.begin_fill()
for _ in range(6):
    t.forward(50)
    t.left(60)
t.end_fill()

turtle.done()