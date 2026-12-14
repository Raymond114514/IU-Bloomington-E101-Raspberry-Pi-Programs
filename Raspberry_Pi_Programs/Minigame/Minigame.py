from abc import ABC, abstractmethod

class Minigame(ABC):

    Black = (0, 0, 0)
    background = [Black] * 64

    def __init__(self):
        self.finished = False
        self.won = False

    @abstractmethod
    def Move(self, dx, dy, button_pressed):
        pass

    @abstractmethod
    def Update(self, dt):
        pass

    @abstractmethod
    def Draw(self):
        pass

    @abstractmethod
    def GetResultText(self):
        pass

    def IsFinished(self):
        return self.finished