# import colorgram
#
# color_list = []
# colors = colorgram.extract('image.jpg', 20)
# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     new_color = (r,g,b)
#     color_list.append(new_color)

color_list = [(198, 13, 32), (248, 236, 25), (40, 76, 188), (244, 247, 253), (39, 216, 69), (238, 227, 5), (227, 159, 49), (29, 40, 154), (212, 76, 15), (17, 153, 17), (241, 36, 161), (195, 16, 12), (223, 21, 120), (68, 10, 31), (61, 15, 8), (223, 141, 206), (11, 97, 62)]

import turtle as t
import random

t.colormode(255)
tim = t.Turtle()
tim.speed("fastest")
tim.hideturtle()
tim.penup()
tim.goto(-250, -250)


for _ in range(10):
    tim.pendown()
    for _ in range(10):
        color = color_list[random.randint(0, len(color_list) - 1)]
        tim.dot(20, color)
        tim.penup()
        tim.forward(50)
        tim.pendown()
    tim.penup()
    tim.forward(-500)
    tim.left(90)
    tim.forward(50)
    tim.right(90)








screen = t.Screen()
screen.exitonclick()


