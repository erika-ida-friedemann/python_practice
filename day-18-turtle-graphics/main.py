import random
import turtle as t
from turtledemo import colormixer

tim = t.Turtle()
t.colormode(255)

def random_color():
    R = random.randint(0,255)
    G = random.randint(0,255)
    B = random.randint(0,255)
    return (R,G,B)

def random_walk():
    tim.forward(30)
    angle = [0, 90, 180, 270]
    tim.left(random.choice(angle))

tim.speed("fastest")
for _ in range(10):
    tim.color(random_color())
    tim.circle(100)
    tim.left(360/10)





screen = t.Screen()
screen.exitonclick()





