# Write a program to set screen size, 
# colour for turtle graphics and draw a polygon using turtle?

import turtle
t=turtle.Turtle()
t.fillcolor("pink")
for i in range(0,6):
    t.begin_fill()
    t.forward(50)
    t.right(60)
t.end_fill()

