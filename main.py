from turtle import Screen
from snake import Snake
import time
from food import Food

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Welcome to Snake Game")
screen.tracer(0)
game_is_on = True

snake = Snake()
food = Food()



screen.onkey(snake.up, "Up")
screen.onkey(snake.right, "Right")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.listen()

while game_is_on:
    screen.update()
    time.sleep(0.5)
    snake.move()

    #Detect collision with the food
    if snake.snake_head.distance(food) < 15:
        food.refresh()




screen.exitonclick()