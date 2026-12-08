from turtle import Turtle

class Ball(Turtle):
    def __init__(self):
        Turtle.__init__(self)
        self.shape("circle")
        self.color("white")
        self.penup()
        self.x_move = 10
        self.y_move = 10

    def move(self):
        self.goto(self.xcor()+self.x_move, self.ycor()+self.y_move)

    def bounce_y(self):
        self.y_move *= -1

    def bounce_x(self):
        self.x_move *= -1

    def reset_position(self):
        self.goto(0,0)
        self.x_move *= -1

    def increase_speed(self):
        self.x_move *= 1.2
        self.y_move *= 1.2
