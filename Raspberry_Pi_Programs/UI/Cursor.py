import time
from UI.LEDMatrixPainter import LEDMatrixPainter
from Input.InputManager import InputManager

class Cursor():

    flash_start_time = -1
    dark_duration = 0.5
    flash_duration = 0.5
    dark_start_time = time.perf_counter()
    is_flash = False

    def __init__(self, position, color):
        self.position = position # position is a tuple
        self.color = color # color is a tuple

    def GetPosition(self):
        return self.position

    def Move(self, x, y):

        new_x = self.position[0] + x
        new_y = self.position[1] + y

        if new_x > 7 or new_x < 0:
            new_x = self.position[0]
        if new_y > 7 or new_y < 0:
            new_y = self.position[1]

        new_position = (new_x, new_y)

        self.position = new_position

    def changeColor(self, new_color):
        self.color = new_color

    def isFlash(self):
    
        current_dark_time = 0
        
        if not self.is_flash:
            current_dark_time = time.perf_counter() - self.dark_start_time

            if current_dark_time >= self.dark_duration:
                self.flash_start_time = time.perf_counter()
                self.is_flash = True

        elif self.is_flash:
                
            current_flash_time = time.perf_counter() - self.flash_start_time
            
            if current_flash_time >= self.flash_duration:
                self.dark_start_time = time.perf_counter()
                self.flash_start_time = -1
                self.is_flash = False
                return False

            return True
            
        return False

    def Draw(self):
        if self.isFlash():
            LEDMatrixPainter.draw_pixel(self.position[0], self.position[1], self.color)
