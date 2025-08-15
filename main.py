import turtle
turtle.Screen().bgcolor("Purple")
turtle.Screen().setup(300,400)
polygon= turtle.Turtle()
number_of_sides = 4
side_length = 100
angle= 360 / number_of_sides
for i in range(number_of_sides):
    polygon.forward(side_length)
    polygon.right(angle)
turtle.done()