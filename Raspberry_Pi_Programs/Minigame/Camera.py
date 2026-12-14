import random

from Minigame.Minigame import Minigame
from UI.LEDMatrixPainter import LEDMatrixPainter

class Camera(Minigame):

    GAME_DURATION = 20.0  # seconds

    def __init__(self):
        self.timer = 0.0
        self.finished = False
        self.won = False

        self.camera_center = (4,4)

        self.space_object = (0.0, 0.0)
        self.space_object_target = (0, 0)
        self.space_object_speed = 1.5  # Pixels per second

    def Move(self, dx, dy):
        self.camera_center = (
            self.Clamp(self.camera_center[0] + dx, 0, 7),
            self.Clamp(self.camera_center[1] + dy, 0, 7)
        )

    def Update(self, dt, button_pressed):
        if self.finished:
            return

        self.timer += dt

        self.UpdateSpaceObjectPosition(dt)

        if button_pressed:
            if self.camera_center == (
                round(self.space_object[0]),
                round(self.space_object[1])
            ):
                self.finished = True
                self.won = True

        if self.timer >= self.GAME_DURATION:
            self.finished = True
            self.won = False

    def UpdateSpaceObjectPosition(self, dt):
        x, y = self.space_object
        target_x, target_y = self.space_object_target

        dx = target_x - x
        dy = target_y - y

        distance = (dx * dx + dy * dy) ** 0.5

        if distance < 0.01:
            self.space_object_target = (
                random.randint(0, 7),
                random.randint(0, 7)
            )
            return

        step = min(self.space_object_speed * dt, distance)

        self.space_object = (
            x + dx / distance * step,
            y + dy / distance * step
        )

    @staticmethod
    def Clamp(value, min_value, max_value):
        return max(min_value, min(value, max_value))

    def RenderCameraLens(self):
        x, y = self.camera_center
        lens = [(x-1, y), (x+1, y), (x, y-1), (x, y+1)]
        for pixel in lens:
            if 0 <= pixel[0] < 8 and 0 <= pixel[1] < 8:
                LEDMatrixPainter.draw_pixel(pixel[0], pixel[1], (255, 255, 255))

    def Draw(self):
        LEDMatrixPainter.draw_pixels(self.background)
        self.RenderCameraLens()
        LEDMatrixPainter.draw_pixel(
            round(self.space_object[0]),
            round(self.space_object[1]),
            (255, 0, 0)
        )

    def GetResultText(self):
        if self.won:
            return "You won!"
        else:
            return "You lost!"