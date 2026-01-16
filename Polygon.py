import turtle
turtle.Screen().bgcolor("orange")
turtle.Screen().setup(300,400)
polygon = turtle.Turtle()

for i in range(9):
    polygon.forward(50)
    polygon.left(40)

turtle.done()    