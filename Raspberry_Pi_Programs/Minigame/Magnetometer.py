import random
import math

from Minigame.Minigame import Minigame
from UI.LEDMatrixPainter import LEDMatrixPainter
from Runtime.ToolObjects import ToolObjects


class Magnetometer(Minigame):

    # =========================
    # Settings
    # =========================

    GAME_DURATION = 15.0
    HOLD_DURATION = 1.0
    TARGET_COUNT = 3

    TARGET_COLOR = (255, 255, 0)
    POINTER_COLOR = (255, 0, 0)
    CENTER_COLOR = (255, 255, 255)
    BORDER_COLOR = (255, 255, 255)

    TARGET_LENGTH = 2
    POINTER_LENGTH = 3

    CENTER = (3, 3)

    # Gyroscope settings
    GYRO_AXIS = "z"
    GYRO_SENSITIVITY = 0.1

    DIRECTIONS = [
        (0, -1),
        (1, -1),
        (1, 0),
        (1, 1),
        (0, 1),
        (-1, 1),
        (-1, 0),
        (-1, -1)
    ]

    # =========================
    # Initialization
    # =========================

    def __init__(self):
        super().__init__()

        self.timer = 0.0
        self.hold_timer = 0.0

        self.completed_targets = 0

        # Relative orientation: initial direction is 0 degrees
        self.angle = 0.0
        self.current_direction = 0

        self.target_direction = random.randint(1, 7)

    # =========================
    # Input
    # =========================

    def Move(self, dx, dy):
        pass

    # =========================
    # Gyroscope
    # =========================

    def UpdateDirection(self, dt):
        gyro = ToolObjects.sense.get_gyroscope_raw()

        # Angular velocity in radians per second
        angular_velocity = gyro[self.GYRO_AXIS]

        # Integrate angular velocity into relative angle
        self.angle += (
            math.degrees(angular_velocity)
            * self.GYRO_SENSITIVITY
            * dt
        )

        self.angle %= 360

        # Convert angle to 8 directions
        self.current_direction = round(
            self.angle / 45
        ) % 8

    def GenerateTarget(self):
        previous_direction = self.target_direction

        choices = [
            i for i in range(8)
            if i != previous_direction
        ]

        self.target_direction = random.choice(choices)

    # =========================
    # Update
    # =========================

    def Update(self, dt, button_pressed=False):
        if self.finished:
            return

        self.timer += dt

        if self.timer >= self.GAME_DURATION:
            self.finished = True
            self.won = False
            return

        self.UpdateDirection(dt)

        if self.current_direction == self.target_direction:
            self.hold_timer += dt

            if self.hold_timer >= self.HOLD_DURATION:
                self.completed_targets += 1
                self.hold_timer = 0.0

                if self.completed_targets >= self.TARGET_COUNT:
                    self.finished = True
                    self.won = True
                else:
                    self.GenerateTarget()

        else:
            self.hold_timer = 0.0

    # =========================
    # Rendering
    # =========================

    def DrawPointer(self, direction, color, length):
        dx, dy = self.DIRECTIONS[direction]
        center_x, center_y = self.CENTER

        for i in range(1, length + 1):
            x = center_x + dx * i
            y = center_y + dy * i

            if 0 <= x < 8 and 0 <= y < 8:
                LEDMatrixPainter.draw_pixel(x, y, color)

    def Draw(self):
        LEDMatrixPainter.draw_pixels(self.background)

        # White L-shaped border
        for i in range(8):
            LEDMatrixPainter.draw_pixel(
                7, i, self.BORDER_COLOR
            )
            LEDMatrixPainter.draw_pixel(
                i, 7, self.BORDER_COLOR
            )

        # Orientation pointer (red, length 3)
        self.DrawPointer(
            self.current_direction,
            self.POINTER_COLOR,
            self.POINTER_LENGTH
        )

        # Target pointer (yellow, length 2)
        # Higher rendering priority
        self.DrawPointer(
            self.target_direction,
            self.TARGET_COLOR,
            self.TARGET_LENGTH
        )

        # Center
        LEDMatrixPainter.draw_pixel(
            *self.CENTER,
            self.CENTER_COLOR
        )

    # =========================
    # Results
    # =========================

    def GetResultText(self):
        if self.won:
            return "You won!"
        else:
            return "Time's up!"