Name: Keenan Weis
Date: January 2026
Project 1 – Turtle Scene

This program creates a simple outdoor scene using Python Turtle graphics.
It demonstrates variables, loops, conditionals, background color, and
basic drawing commands. The scene includes a sun, grass, house, tree,
and stars in the sky.

import.turtle


# Setup and Background
screen = turtle.Screen()
screen.bgcolor("lightblue")   # Background requirement

t = turtle.Turtle()
t.speed(0)


# Variables

sun_size = 40
num_stars = 10
tree_height = 100


# Draw Sun
t.penup()
t.goto(-250, 150)
t.pendown()
t.color("yellow")
t.begin_fill()
t.circle(sun_size)
t.end_fill()

# Draw Grass (large rectangle)

t.penup()
t.goto(-400, -200)
t.pendown()
t.color("green")
t.begin_fill()
t.forward(800)
t.right(90)
t.forward(200)
t.right(90)
t.forward(800)
t.right(90)
t.forward(200)
t.end_fill()


# Draw House Base (square)

t.penup()
t.goto(-50, -200)
t.pendown()
t.color("tan")
t.begin_fill()
for i in range(4):        # loop requirement
    t.forward(120)
    t.left(90)
t.end_fill()


# Draw Roof (triangle)

t.penup()
t.goto(-50, -80)
t.pendown()
t.color("maroon")
t.begin_fill()
t.forward(120)
t.left(120)
t.forward(120)
t.left(120)
t.forward(120)
t.end_fill()

# Draw Tree Trunk

t.penup()
t.goto(150, -200)
t.pendown()
t.color("sienna")
t.begin_fill()
for i in range(4):
    t.forward(30)
    t.left(90)
t.end_fill()


# Draw Tree Leaves (conditional)

t.penup()
t.goto(165, -100)
t.pendown()

# Conditional requirement:
# Tree color changes depending on height
if tree_height > 80:
    t.color("darkgreen")
else:
    t.color("lightgreen")

t.begin_fill()
t.circle(60)
t.end_fill()


# Draw Stars (loop)

t.color("white")

for i in range(num_stars):    # loop draws multiple stars
    t.penup()
    t.goto(-300 + i * 60, 200)   # spread stars across sky
    t.pendown()
    t.begin_fill()
    for j in range(5):          # draw a simple star shape
        t.forward(10)
        t.right(144)
    t.end_fill()

# Finish

t.hideturtle()
screen.mainloop()
