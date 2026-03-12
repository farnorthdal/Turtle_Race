from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10

class CarManager(Turtle):

    car_speed = STARTING_MOVE_DISTANCE

    def __init__(self):
        super().__init__()
        self.shape("square")
        self.penup()
        self.shapesize(stretch_wid=1, stretch_len=2)
        self.color(random.choice(COLORS))
        self.goto(275, random.randint(-250,250))

    def move(self):
        new_x = self.xcor() - self.car_speed
        self.goto(new_x, self.ycor())

    @classmethod
    def increase_speed(cls):
        cls.car_speed += MOVE_INCREMENT