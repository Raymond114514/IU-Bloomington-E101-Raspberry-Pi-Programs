from UI.LEDMatrixPainter import LEDMatrixPainter
from UI.MenuOption import MenuOption

from Minigame.GasSamples import GasSamples
from Minigame.RandomNumber import RandomNumber
from Minigame.Camera import Camera
from Minigame.Magnetometer import Magnetometer
from Minigame.Radio import Radio
from Minigame.Wiring import Wiring
from Minigame.Asteroids import Asteroids
from Minigame.TelemetricData import TelemetricData


class MainMenu():

    hovered_option = None

    PINK = (255, 192, 203)
    ORANGE = (255, 128, 0)
    YELLOW = (255, 255, 0)
    GREEN = (0, 128, 0)
    CYAN = (0, 255, 255)
    BLUE = (0, 150, 255)
    RED = (165, 42, 42)
    VIOLET = (127, 0, 255)


    def __init__(self):
        self.background = self.InitBackground()

        self.option1 = MenuOption("option1", "upperleft", self.RED, minigame=RandomNumber())
        self.option2 = MenuOption("option2", "upper", self.ORANGE, minigame=Camera())
        self.option3 = MenuOption("option3", "upperright", self.YELLOW, minigame=Asteroids())

        self.option4 = MenuOption("option4", "left", self.GREEN, minigame=Magnetometer())
        self.option5 = MenuOption("option5", "right", self.CYAN, minigame=Radio())

        self.option6 = MenuOption("option6", "lowerleft", self.BLUE, minigame=TelemetricData())
        self.option7 = MenuOption("option7", "lower", self.PINK, minigame=Wiring())
        self.option8 = MenuOption("option8", "lowerright", self.VIOLET, minigame=GasSamples())

        self.menu_options = [
            self.option1, self.option2, self.option3,
            self.option4, self.option5,
            self.option6, self.option7, self.option8
        ]

    def Draw(self):
        LEDMatrixPainter.draw_pixels(self.background)
        self.DrawOptions()

    def CheckHover(self, cursor_position):
        self.hovered_option = None

        for option in self.menu_options:
            if option.isInside(cursor_position):
                self.hovered_option = option
                break

    def DrawOptions(self):
        for option in self.menu_options:
            if option == self.hovered_option:
                option.Draw(hovered=True)
            else:
                option.Draw(hovered=False)

    def InitBackground(self):

        black = (0, 0, 0)

        background = [black] * 64  # Fill the entire background with black

        return background