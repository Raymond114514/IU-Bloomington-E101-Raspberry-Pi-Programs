from Scene.GameScene import GameScene
from Scene.MainMenuScene import MainMenuScene

from UI.SceneTransition import SceneTransition

################################################

sceneTransition = SceneTransition()
current_scene = MainMenuScene(sceneTransition)

def SwitchScene(new_scene):
    global current_scene
    current_scene = new_scene

def Render():
    if sceneTransition.phase != "message":
        current_scene.Render()

def Update():
    #if not sceneTransition.is_transitioning:
    current_scene.Update()
    sceneTransition.Update()

while True:

    if sceneTransition.ShouldSwitchScene():
        if isinstance(current_scene, MainMenuScene):
            minigame = current_scene.mainMenu.hovered_option.minigame
            SwitchScene(GameScene(minigame, sceneTransition))
        elif isinstance(current_scene, GameScene):
            SwitchScene(MainMenuScene(sceneTransition))

    Update()
    Render()