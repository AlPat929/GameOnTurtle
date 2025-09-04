import turtle
from turtle import *
import gameField
trt = Turtle()
trt.hideturtle()
screen = Screen()
screen.title("Game On Turtle")
trt.speed(0)
gameField = gameField.GameField(-100, -100, 40, 40, 10, 10, trt)
screen.onclick(gameField.click)
gameField.randomize(20)
mainloop()