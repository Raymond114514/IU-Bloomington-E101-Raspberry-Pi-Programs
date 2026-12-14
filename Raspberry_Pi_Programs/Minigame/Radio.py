import random

from Minigame.Minigame import Minigame
from UI.LEDMatrixPainter import LEDMatrixPainter


class Radio(Minigame):

    GAME_DURATION = 20.0

    PATH_COLOR = (0, 100, 255)
    START_COLOR = (0, 255, 0)
    END_COLOR = (255, 0, 0)
    CURSOR_COLOR = (255, 255, 255)
    COMPLETED_COLOR = (0, 255, 100)

    def __init__(self):
        super().__init__()

        self.timer = 0.0

        self.start = (0, random.randint(0, 7))
        self.end = (7, random.randint(0, 7))

        self.path = self.GeneratePath()
        self.path_index = 0

    # =========================
    # Path Generation
    # =========================

    def GeneratePath(self):

        directions = [
            (1, 0), (-1, 0),
            (0, 1), (0, -1)
        ]

        def Search(position, path, visited):

            if position == self.end:
                return path

            moves = directions.copy()
            random.shuffle(moves)

            for dx, dy in moves:
                new_pos = (
                    position[0] + dx,
                    position[1] + dy
                )

                x, y = new_pos

                if not (0 <= x < 8 and 0 <= y < 8):
                    continue

                if new_pos in visited:
                    continue

                # Prevent extra connections and loops
                neighbors = sum(
                    (x + nx, y + ny) in visited
                    for nx, ny in directions
                )

                if neighbors != 1:
                    continue

                visited.add(new_pos)

                result = Search(
                    new_pos,
                    path + [new_pos],
                    visited
                )

                if result is not None:
                    return result

                visited.remove(new_pos)

            return None

        # Retry until a valid path is found
        while True:
            result = Search(
                self.start,
                [self.start],
                {self.start}
            )

            if result is not None:
                return result

    # =========================
    # Input
    # =========================

    def Move(self, dx, dy):
        if self.finished:
            return

        if dx == 0 and dy == 0:
            return

        x, y = self.path[self.path_index]
        new_position = (x + dx, y + dy)

        # Ignore movement outside the screen
        if not (0 <= new_position[0] < 8 and 0 <= new_position[1] < 8):
            return

        if (
            self.path_index + 1 < len(self.path)
            and new_position == self.path[self.path_index + 1]
        ):
            self.path_index += 1

            if self.path_index == len(self.path) - 1:
                self.Win()

        else:
            # Wrong move: restart from Start
            self.path_index = 0

    # =========================
    # Update
    # =========================

    def Update(self, dt, button_pressed=False):
        if self.finished:
            return

        self.timer += dt

        if self.timer >= self.GAME_DURATION:
            self.Lose()

    # =========================
    # Rendering
    # =========================

    def Draw(self):
        LEDMatrixPainter.draw_pixels(self.background)

        # Full target path
        for x, y in self.path:
            LEDMatrixPainter.draw_pixel(
                x, y, self.PATH_COLOR
            )

        # Completed path
        for x, y in self.path[:self.path_index]:
            LEDMatrixPainter.draw_pixel(
                x, y, self.COMPLETED_COLOR
            )

        # Start and End
        LEDMatrixPainter.draw_pixel(
            *self.start,
            self.START_COLOR
        )

        LEDMatrixPainter.draw_pixel(
            *self.end,
            self.END_COLOR
        )

        # Current cursor
        LEDMatrixPainter.draw_pixel(
            *self.path[self.path_index],
            self.CURSOR_COLOR
        )

    # =========================
    # Results
    # =========================

    def Win(self):
        self.finished = True
        self.won = True


    def Lose(self):
        self.finished = True
        self.won = False


    def GetResultText(self):
        if self.won:
            return "You won!"
        return "Time's up!"