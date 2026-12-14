from UI.Renderer import Renderer
from Input.InputManager import InputManager

from UI.MainMenu import MainMenu
from UI.Cursor import Cursor

class MainMenuScene():

    def __init__(self, sceneTransition):

        self.mainMenu = MainMenu()
        self.cursor = Cursor((4, 4), (200, 0, 0))
        self.sceneTransition = sceneTransition
        
        ################
        self.ui_objects = [self.mainMenu, self.cursor, self.sceneTransition]
        ################

    def Update(self):

        movement, clicked = InputManager.GetInput()

        if not self.sceneTransition.is_transitioning:
             self.cursor.Move(*movement)
        
        self.mainMenu.CheckHover(self.cursor.GetPosition())
        if clicked and self.mainMenu.hovered_option is not None and not self.sceneTransition.is_transitioning:
            self.sceneTransition.StartTransition()

    def Render(self):
        Renderer.Render(self.ui_objects)