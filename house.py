import turtle

# Set up screen
screen = turtle.Screen()
screen.title("2D House with Turtle")
screen.bgcolor("skyblue")

pen = turtle.Turtle()
pen.pensize(3)
pen.speed(3)

# Draw base of house
pen.penup()
pen.goto(-100, -100)
pen.pendown()
pen.color("orange")
pen.begin_fill()
for _ in range(4):
    pen.forward(200)
    pen.left(90)
pen.end_fill()

# Draw roof
pen.color("red")
pen.begin_fill()
pen.goto(-100, 100)
pen.goto(0, 200)
pen.goto(100, 100)
pen.goto(-100, 100)
pen.end_fill()

# Draw door
pen.penup()
pen.goto(-30, -100)
pen.pendown()
pen.color("brown")
pen.begin_fill()
pen.goto(-30, 0)
pen.goto(30, 0)
pen.goto(30, -100)
pen.goto(-30, -100)
pen.end_fill()

# Draw left window
pen.penup()
pen.goto(-80, 20)
pen.pendown()
pen.color("lightblue")
pen.begin_fill()
for _ in range(4):
    pen.forward(40)
    pen.left(90)
pen.end_fill()

# Draw right window
pen.penup()
pen.goto(40, 20)
pen.pendown()
pen.begin_fill()
for _ in range(4):
    pen.forward(40)
    pen.left(90)
pen.end_fill()

# Hide turtle and finish
pen.hideturtle()
screen.mainloop()


