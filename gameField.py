from turtle import *
from random import randint


class Cell:
    def draw(self, x, y, width, height, color, state = None):
        self.turtle.fillcolor(color)
        self.turtle.begin_fill()
        self.turtle.penup()
        self.turtle.pencolor("BLACK")
        self.turtle.goto(x, y)
        self.turtle.pendown()
        self.turtle.goto(x + width, y)
        self.turtle.goto(x + width, y + height)
        self.turtle.goto(x, y + height)
        self.turtle.goto(x, y)
        self.turtle.end_fill()
        self.turtle.penup()

    def __init__(self, x, y, width, height, color, turtle: Turtle, state = None):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        self.turtle = turtle
        self.state = state
        self.draw(x, y, width, height, color, turtle,)

    def recolor(self):
        if self.color == "WHITE":
            self.color = "BLACK"
            self.draw(self.x, self.y, self.width, self.height, self.color)
        else:
            self.color = "WHITE"
            self.draw(self.x, self.y, self.width, self.height, self.color)

class GameField:

    def __init__(self, x, y, width, height, colX, colY, turtle: Turtle):
        self.turtle = turtle
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.colX = colX
        self.colY = colY
        self.cells = []
        self.buttonsX = []
        self.buttonsY = []
        for i in range(self.colX):
            for j in range(colX):
                self.cells.append(Cell(self.x + j * self.width, self.y + i * self.height, self.width, self.height, "WHITE", turtle))
        for j in range(self.colY):
            self.buttonsX.append(Cell(self.x + j * self.width, self.y - self.height, self.width, self.height, "GREEN", turtle, ("Y", j + 1)))
        for i in range(colY):
            self.buttonsY.append(Cell(self.x - self.width, self.y + i * self.height, self.width, self.height, "BLUE", turtle,("X", i + 1)))

    def click(self, mouseX, mouseY):
        if not self.turtle.isdown():
            if self.x < mouseX < self.x + self.colX * self.width and self.y - self.height < mouseY < self.y:
                self.recolor_line("X" + str((mouseX - self.x) // self.width))
            elif self.x - self.width < mouseX < self.x and self.y < mouseY < self.y + self.height * self.colY:
                self.recolor_line("Y" + str((mouseY - self.y) // self.height))

    def recolor_line(self, state):
        if state[0] == "Y":
            for i in range(int(state[1]) * self.colX, (int(state[1]) + 1) * self.colX):
                self.cells[i].recolor()
        elif state[0] == "X":
            for i in range(int(state[1]), int(state[1]) + self.colY * self.colX, self.colX):
                self.cells[i].recolor()

    def randomize(self, quantity):
        for i in range(quantity):
            if randint(0, 1) == 0:
                self.recolor_line("X" + str(randint(1, self.colY)))
            else:
                self.recolor_line("Y" + str(randint(1, self.colX)))

