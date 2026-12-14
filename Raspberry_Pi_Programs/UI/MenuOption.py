import math
import time

from UI.LEDMatrixPainter import LEDMatrixPainter


class MenuOption:

    # Gradient settings
    GRADIENT_SPEED = 3.0
    GRADIENT_OFFSET = 0.9
    MIN_BRIGHTNESS = 0.35
    MAX_BRIGHTNESS = 1.0

    OUTLINE_COLOR = (255, 255, 255)

    def __init__(self, name, direction, color, minigame):
        self.name = name
        self.direction = direction
        self.color = color
        self.minigame = minigame

        self.position_range = []
        self.outline_range = []

        self.GeneratePositionRange()

    def GeneratePositionRange(self):
        self.position_range = []
        self.outline_range = []

        origins = {
            "upperleft": (0, 0),
            "upper": (3, 0),
            "upperright": (6, 0),
            "left": (0, 3),
            "right": (6, 3),
            "lowerleft": (0, 6),
            "lower": (3, 6),
            "lowerright": (6, 6)
        }

        if self.direction not in origins:
            return

        origin = origins[self.direction]

        # 2x2 square
        for y in range(2):
            for x in range(2):
                self.position_range.append((
                    origin[0] + x,
                    origin[1] + y
                ))

        # White outline around the square
        for y in range(origin[1] - 1, origin[1] + 3):
            for x in range(origin[0] - 1, origin[0] + 3):

                if (
                    0 <= x < 8
                    and 0 <= y < 8
                    and (x, y) not in self.position_range
                ):
                    self.outline_range.append((x, y))

    def GetGradientColor(self, layer):
        t = time.perf_counter()

        phase = t * self.GRADIENT_SPEED - layer * self.GRADIENT_OFFSET

        brightness = (math.sin(phase) + 1) / 2

        brightness = (
            self.MIN_BRIGHTNESS
            + brightness * (
                self.MAX_BRIGHTNESS - self.MIN_BRIGHTNESS
            )
        )

        return tuple(
            int(channel * brightness)
            for channel in self.color
        )

    def Draw(self, hovered=False):
        if not hovered:
            for x, y in self.position_range:
                LEDMatrixPainter.draw_pixel(x, y, self.color)
            return

        origins = {
            "upperleft": (0, 0),
            "upper": (3, 0),
            "upperright": (6, 0),
            "left": (0, 3),
            "right": (6, 3),
            "lowerleft": (0, 6),
            "lower": (3, 6),
            "lowerright": (6, 6)
        }

        origin = origins[self.direction]

        # Corner options: diagonal gradient
        if self.direction in (
            "upperleft", "upperright",
            "lowerleft", "lowerright"
        ):
            colors = [
                self.GetGradientColor(i)
                for i in range(3)
            ]

            for x, y in self.position_range:
                local_x = x - origin[0]
                local_y = y - origin[1]

                if "right" in self.direction:
                    local_x = 1 - local_x

                if "lower" in self.direction:
                    local_y = 1 - local_y

                layer = local_x + local_y

                LEDMatrixPainter.draw_pixel(
                    x, y, colors[layer]
                )

        # Side options: two gradient layers
        else:
            colors = [
                self.GetGradientColor(i)
                for i in range(2)
            ]

            for x, y in self.position_range:
                if self.direction in ("upper", "lower"):
                    layer = y - origin[1]
                    if self.direction == "lower":
                        layer = 1 - layer
                else:
                    layer = x - origin[0]
                    if self.direction == "right":
                        layer = 1 - layer

                LEDMatrixPainter.draw_pixel(
                    x, y, colors[layer]
                )

        # Fixed white outline
        for x, y in self.outline_range:
            LEDMatrixPainter.draw_pixel(
                x, y, self.OUTLINE_COLOR
            )

    def isInside(self, dot):
        return dot in self.position_range