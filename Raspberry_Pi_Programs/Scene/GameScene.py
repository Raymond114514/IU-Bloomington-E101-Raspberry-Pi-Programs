from UI.Renderer import Renderer
from Input.InputManager import InputManager
import time

class GameScene():

    def __init__(self, minigame, sceneTransition):
        self.minigame = minigame
        self.sceneTransition = sceneTransition
        self.last_time = time.perf_counter()

    def Update(self):
        if not self.sceneTransition.is_transitioning:
            movement, clicked = InputManager.GetInput()

            current_time = time.perf_counter()
            dt = current_time - self.last_time
            self.last_time = current_time
    
            self.minigame.Move(*movement)
            self.minigame.Update(dt, clicked)


        if self.minigame.finished and not self.sceneTransition.is_transitioning:
            self.sceneTransition.StartTransition(self.minigame.GetResultText())

    def Render(self):
        self.minigame.Draw()
        Renderer.Render([self.sceneTransition])
        time.sleep(1 / 30)