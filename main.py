import time
from turtle import Screen

import car_manager
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

counter = 0

player = Player()
scoreboard = Scoreboard()
cars = []
screen.listen()
screen.onkey(player.move_up, "Up")

game_is_on = True
while game_is_on:
    counter += 1
    time.sleep(0.1)
    if player.ycor() >= 285:
        player.reset()
        scoreboard.update_scoreboard()
        CarManager.increase_speed()
    if counter % 6 == 0:
        car = CarManager()
        cars.append(car)
        for car in cars:
            car.move()
            if player.distance(car) < 20:
                game_is_on = False
                scoreboard.game_over()
    screen.update()

screen.exitonclick()

