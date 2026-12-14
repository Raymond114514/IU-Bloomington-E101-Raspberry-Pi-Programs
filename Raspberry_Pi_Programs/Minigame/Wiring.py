import random
import time

from Minigame.Minigame import Minigame
from UI.LEDMatrixPainter import LEDMatrixPainter


class Wiring(Minigame):

    class wire:
        def __init__(self, color, y):
            self.color = color
            self.y = y
            self.connected = False

    RED = (255, 0, 0)
    YELLOW = (255, 255, 0)
    GREEN = (0, 255, 0)
    BLUE = (0, 0, 255)

    GAME_DURATION = 30.0

    FLASH_DURATION = 0.5
    DARK_DURATION = 0.5
    LINE_BRIGHTNESS = 0.4

    def __init__(self):
        super().__init__()

        self.left_wires = self.RandomlyGenerateWires()
        self.right_wires = self.RandomlyGenerateWires()

        self.selected_index = 0
        self.connecting = False
        self.cursor_position = (7, self.right_wires[0].y)

        self.connections = {}

        self.timer = 0.0
        self.flash_timer = 0.0

    def RandomlyGenerateWires(self):
        colors = [self.RED, self.YELLOW, self.GREEN, self.BLUE]
        heights = [0, 2, 4, 6]

        random.shuffle(colors)

        wires = []

        for i in range(4):
            wires.append(self.wire(colors[i], heights[i]))

        return wires

    def Move(self, dx, dy):
        if self.finished:
            return

        if not self.connecting:
            if dy == 0:
                return

            # Select next unconnected wire
            index = self.selected_index

            for _ in range(4):
                index = (index + (1 if dy > 0 else -1)) % 4

                if not self.right_wires[index].connected:
                    self.selected_index = index
                    break

        else:
            x, y = self.cursor_position

            self.cursor_position = (
                self.Clamp(x + dx, 0, 7),
                self.Clamp(y + dy, 0, 7)
            )

    def Update(self, dt, button_pressed):
        if self.finished:
            return

        self.timer += dt
        self.flash_timer += dt

        if button_pressed:
            if not self.connecting:
                self.connecting = True
                self.cursor_position = (
                    7,
                    self.right_wires[self.selected_index].y
                )

            else:
                self.TryConnect()

        if self.timer >= self.GAME_DURATION and not self.finished:
            self.finished = True
            self.won = False

    def TryConnect(self):
        x, y = self.cursor_position

        if x != 0:
            return

        selected = self.right_wires[self.selected_index]

        for wire in self.left_wires:
            if (
                wire.y == y
                and wire.color == selected.color
                and not wire.connected
            ):
                selected.connected = True
                wire.connected = True

                self.connections[self.selected_index] = (
                    self.cursor_position
                )

                self.connecting = False

                # All wires connected
                if all(w.connected for w in self.right_wires):
                    self.finished = True
                    self.won = True
                    return

                # Select lowest unconnected index
                self.selected_index = next(
                    i for i, w in enumerate(self.right_wires)
                    if not w.connected
                )

                self.cursor_position = (
                    7,
                    self.right_wires[self.selected_index].y
                )
                return

    @staticmethod
    def Clamp(value, min_value, max_value):
        return max(min_value, min(value, max_value))

    def DrawLine(self, start, end, color):
        # Bresenham line algorithm
        x1, y1 = start
        x2, y2 = end

        dx = abs(x2 - x1)
        dy = abs(y2 - y1)

        sx = 1 if x1 < x2 else -1
        sy = 1 if y1 < y2 else -1

        error = dx - dy

        while True:
            LEDMatrixPainter.draw_pixel(x1, y1, color)

            if (x1, y1) == (x2, y2):
                break

            e2 = 2 * error

            if e2 > -dy:
                error -= dy
                x1 += sx

            if e2 < dx:
                error += dx
                y1 += sy

    def DrawConnection(self, index, end):
        wire = self.right_wires[index]

        start = (7, wire.y)

        dim_color = tuple(
            int(c * self.LINE_BRIGHTNESS)
            for c in wire.color
        )

        self.DrawLine(start, end, dim_color)

    def RenderWires(self):
        for wire in self.left_wires:
            LEDMatrixPainter.draw_pixel(0, wire.y, wire.color)

        for i, wire in enumerate(self.right_wires):

            # Blink selected wire during selection
            if (
                not self.connecting
                and i == self.selected_index
                and self.flash_timer % (
                    self.FLASH_DURATION + self.DARK_DURATION
                ) < self.DARK_DURATION
            ):
                continue

            LEDMatrixPainter.draw_pixel(7, wire.y, wire.color)

    def Draw(self):
        LEDMatrixPainter.draw_pixels(self.background)

        # Completed connections, ascending index order
        for index in sorted(self.connections):
            self.DrawConnection(
                index,
                self.connections[index]
            )

        # Active connection drawn afterward
        if self.connecting:
            self.DrawConnection(
                self.selected_index,
                self.cursor_position
            )

        # Endpoints drawn last at full brightness
        self.RenderWires()

        if self.connecting:
            x, y = self.cursor_position

            LEDMatrixPainter.draw_pixel(
                x, y,
                self.right_wires[self.selected_index].color
            )

    def GetResultText(self):
        if self.won:
            return "You won!"
        else:
            return "Time's up!"