import random

from Minigame.Minigame import Minigame
from UI.LEDMatrixPainter import LEDMatrixPainter
from Runtime.ToolObjects import ToolObjects

class RandomNumber(Minigame):



    def __init__(self):
        self.random_number = random.randint(1, 9)
        self.timer = 0
        self.is_showing = False
        self.finished = False
        self.letter = ""

    def Move(self, dx, dy):
        None

    def Update(self, dt, button_pressed):

        self.timer += dt

        self.is_showing = False

        if self.timer <= 3:
            self.letter = "?"
            self.is_showing = True
        elif 3 < self.timer <= 3 + 5:
            self.letter = "."
            self.is_showing = True
        elif 3 + 5 < self.timer <= 3 + 5 + 5:
            self.letter = str(self.random_number)
            self.is_showing = True
        else:
            self.finished = True


    def Draw(self):
        LEDMatrixPainter.draw_pixels(self.background)
        if self.is_showing:
            self.ShowLetter(self.letter)

    def ShowLetter(self, letter):

        if letter == ".":
            result = [(0, 0, 0)] * 64

            # Three 2x2 blocks
            for start_x in (0, 3, 6):
                for y in (3, 4):
                    for x in range(start_x, start_x + 2):
                        result[y * 8 + x] = (255, 255, 255)

        else:
            pixels = ToolObjects.sense._get_char_pixels(letter)

            result = [(0, 0, 0)] * 64

            for y in range(5):
                for x in range(8):
                    new_x = y + 1
                    new_y = 7 - x

                    result[new_y * 8 + new_x] = pixels[y * 8 + x]

        LEDMatrixPainter.draw_pixels(result)

    def GetResultText(self):
        return None