# Program to draw a circle using Turtle Library

import turtle

# Create turtle screen
screen = turtle.Screen()
screen.title("Circle Drawing")

# Create turtle object
pen = turtle.Turtle()

# Draw a circle
pen.color("blue")
pen.circle(100)

# Finish drawing
turtle.done()
