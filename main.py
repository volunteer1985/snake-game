from turtle import Screen
from snake import Snake
import time
from food import Food
from scoreboard import ScoreBoard

GAME_SPEED = 0.4

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Welcome to Snake Game")
screen.tracer(0)
game_is_on = True

scoreboard = ScoreBoard()
snake = Snake()
food = Food()

screen.onkey(snake.up, "Up")
screen.onkey(snake.right, "Right")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.listen()

while game_is_on:
    screen.update()
    time.sleep(GAME_SPEED)
    snake.move()


    #Detect collision with food
    if snake.snake_head.distance(food) < 15:
        scoreboard.increase_score()
        food.refresh()
        snake.extend()

    #Detect collision with wall
    if snake.snake_head.xcor() > 280 or snake.snake_head.xcor() < -280 or snake.snake_head.ycor() > 280 or snake.snake_head.ycor() < -280:
        game_is_on = False
        scoreboard.game_over()

    #Detect collision with tail
    for segment in snake.segments[2:]:
        if snake.snake_head.distance(segment) <= 10:
            game_is_on = False
            scoreboard.game_over()






screen.exitonclick()