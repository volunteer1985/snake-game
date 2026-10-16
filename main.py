from turtle import Turtle, Screen
import time

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Welcome to Snake Game")
screen.tracer(0)
game_is_on = True
snake = []

starting_positions = [(0, 0),(-20, 0),(-40, 0)]

for position in starting_positions:
    segment = Turtle("square")
    segment.color("white")
    segment.penup()
    segment.goto(position)
    snake.append(segment)

while game_is_on:
    screen.update()
    time.sleep(0.5)
    for segment_number in range(len(snake) - 1, 0, -1):
        new_x = snake[segment_number - 1].xcor()
        new_y = snake[segment_number - 1].ycor()
        snake[segment_number].goto(new_x, new_y)
    snake[0].forward(20)



screen.exitonclick()