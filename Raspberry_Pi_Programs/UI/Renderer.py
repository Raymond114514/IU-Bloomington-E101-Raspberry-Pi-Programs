from Runtime.ToolObjects import ToolObjects
from UI.LEDMatrixPainter import LEDMatrixPainter

class Renderer():

    @classmethod
    def Render(cls, ui_objects):
        for obj in ui_objects:
            obj.Draw()
        ToolObjects.sense.set_pixels(LEDMatrixPainter.pixels)