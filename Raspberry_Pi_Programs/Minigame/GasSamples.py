import random

from Minigame.Minigame import Minigame
from UI.LEDMatrixPainter import LEDMatrixPainter


class GasSamples(Minigame):

    # =========================
    # Settings
    # =========================

    WIDTH = 8
    HEIGHT = 8

    INITIAL_LENGTH = 2
    TARGET_LENGTH = 8

    SNAKE_MOVE_INTERVAL = 0.4
    MIN_GAS_DISTANCE = 4

    HEAD_COLOR = (0, 255, 0)
    BODY_COLOR = (0, 100, 0)
    GAS_COLOR = (255, 255, 255)

    # =========================
    # Initialization
    # =========================

    def __init__(self):
        super().__init__()

        # Head first, tail last
        self.snake = [
            (2 - i, 4)
            for i in range(self.INITIAL_LENGTH)
        ]

        self.direction = (1, 0)
        self.snake_timer = 0.0

        self.gas_position = None

        self.SpawnGas()

    # =========================
    # Input
    # =========================

    def Move(self, dx, dy):
        if self.finished:
            return

        if abs(dx) + abs(dy) != 1:
            return

        # Prevent reversing
        if (dx, dy) == (
            -self.direction[0],
            -self.direction[1]
        ):
            return

        self.direction = (dx, dy)

    # =========================
    # Helpers
    # =========================

    def IsInside(self, position):
        x, y = position

        return (
            0 <= x < self.WIDTH
            and 0 <= y < self.HEIGHT
        )

    # =========================
    # Snake Movement
    # =========================

    def UpdateSnake(self):
        head_x, head_y = self.snake[0]
        dx, dy = self.direction

        new_head = (
            head_x + dx,
            head_y + dy
        )

        # Wall collision
        if not self.IsInside(new_head):
            self.Lose()
            return

        eating = new_head == self.gas_position

        # Tail moves away unless eating
        collision_body = (
            self.snake if eating else self.snake[:-1]
        )

        if new_head in collision_body:
            self.Lose()
            return

        self.snake.insert(0, new_head)

        if eating:
            if len(self.snake) >= self.TARGET_LENGTH:
                self.Win()
            else:
                self.SpawnGas()
        else:
            self.snake.pop()

    # =========================
    # Gas Spawning
    # =========================

    def SpawnGas(self):
        head_x, head_y = self.snake[0]

        empty_positions = [
            (x, y)
            for y in range(self.HEIGHT)
            for x in range(self.WIDTH)
            if (x, y) not in self.snake
        ]

        if not empty_positions:
            self.Win()
            return

        # Prefer positions far from the snake head
        far_positions = [
            (x, y)
            for x, y in empty_positions
            if abs(x - head_x) + abs(y - head_y)
            >= self.MIN_GAS_DISTANCE
        ]

        candidates = far_positions if far_positions else empty_positions

        self.gas_position = random.choice(candidates)

    # =========================
    # Update
    # =========================

    def Update(self, dt, button_pressed):
        if self.finished:
            return

        self.snake_timer += dt

        if self.snake_timer >= self.SNAKE_MOVE_INTERVAL:
            self.snake_timer %= self.SNAKE_MOVE_INTERVAL
            self.UpdateSnake()

    # =========================
    # Rendering
    # =========================

    def Draw(self):
        LEDMatrixPainter.draw_pixels(self.background)

        # Gas
        if self.gas_position is not None:
            LEDMatrixPainter.draw_pixel(
                self.gas_position[0],
                self.gas_position[1],
                self.GAS_COLOR
            )

        # Snake body
        for x, y in self.snake[1:]:
            LEDMatrixPainter.draw_pixel(
                x, y,
                self.BODY_COLOR
            )

        # Snake head
        head_x, head_y = self.snake[0]

        LEDMatrixPainter.draw_pixel(
            head_x,
            head_y,
            self.HEAD_COLOR
        )

    # =========================
    # Game Results
    # =========================

    def Win(self):
        if self.finished:
            return

        self.finished = True
        self.won = True

    def Lose(self):
        if self.finished:
            return

        self.finished = True
        self.won = False

    def GetResultText(self):
        if self.won:
            return "You won!"
        else:
            return "You lost!"