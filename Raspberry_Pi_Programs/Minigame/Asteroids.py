import random
import math
from Minigame.Minigame import Minigame
from UI.LEDMatrixPainter import LEDMatrixPainter

class Asteroids(Minigame):

    ASTEROID_Spawn_Interval = 1.0  # seconds
    SURVIVE_TIME = 15.0  # seconds
    ASTEROID_SPEED = 2.0  # pixels per second

    def __init__(self):
        self.finished = False
        self.won = False
        self.game_timer = 0.0
        self.asteroids = []
        self.asteroid_spawn_timer = 0.0
        self.spaceship_position = (3, 3)

        #Shuffle Bag
        self.spawn_columns = []

    def GenerateAsteroid(self):

        # Refill and shuffle when all columns are used
        if not self.spawn_columns:
            self.spawn_columns = list(range(8))
            random.shuffle(self.spawn_columns)

        asteroid = {
            'x': self.spawn_columns.pop(),
            "raw_y": 0.0,
            'y': 0,
        }

        self.asteroids.append(asteroid)

    def Move(self, dx, dy):
        self.spaceship_position = (
            self.Clamp(self.spaceship_position[0] + dx, 0, 7),
            self.Clamp(self.spaceship_position[1] + dy, 0, 7)
        )

    @staticmethod
    def Clamp(value, min_value, max_value):
        return max(min_value, min(value, max_value))

    def Update(self, dt, button_pressed):
        if self.finished:
            return

        self.UpdateAsteroids(dt)

        self.asteroid_spawn_timer += dt
        if self.asteroid_spawn_timer >= self.ASTEROID_Spawn_Interval:
            self.GenerateAsteroid()
            self.asteroid_spawn_timer = 0.0

        if self.CheckCollision():
            self.finished = True
            self.won = False
            return

        self.game_timer += dt

        if self.game_timer >= self.SURVIVE_TIME:
            self.finished = True
            self.won = True

    def UpdateAsteroids(self, dt):
        for asteroid in self.asteroids:
            asteroid['raw_y'] += self.ASTEROID_SPEED * dt
            asteroid['y'] = math.floor(asteroid['raw_y'])

        self.asteroids = [
            asteroid for asteroid in self.asteroids
            if asteroid['y'] < 8
        ]

    def CheckCollision(self):
        for asteroid in self.asteroids:
            if (asteroid['x'], asteroid['y']) == self.spaceship_position:
                return True
        return False

    def Draw(self):
        LEDMatrixPainter.draw_pixels(self.background)

        LEDMatrixPainter.draw_pixel(
            self.spaceship_position[0],
            self.spaceship_position[1],
            (0, 255, 0)
        )

        for asteroid in self.asteroids:
            LEDMatrixPainter.draw_pixel(
                asteroid['x'],
                asteroid['y'],
                (200, 200, 200)
            )

    def GetResultText(self):
        if self.won:
            return "You won!"
        else:
            return "You were hit!"