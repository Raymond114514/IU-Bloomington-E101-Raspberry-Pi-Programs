import random
import math
from Minigame.Minigame import Minigame
from UI.LEDMatrixPainter import LEDMatrixPainter

class TelemetricData(Minigame):

    GAME_DURATION = 20.0  # seconds

    def __init__(self):
        self.net = {
            "center": (3, 3),
            "positions": []
        }
        self.GenerateNet()

        self.fish = {
            "positions": [(3,3), (3,4)],
            "raw_positions": [(3,3.0), (3,4.0)],
            "speed": 1.0, # pixels per second
        }

        self.finished = False
        self.won = False

        self.timer = 0.0

        self.bar = 0.0 #percentage
        self.bar_fill_speed = 0.5 #percentage per second
        self.bar_deplete_speed = 0.2 #percentage per second

        #################       Speed Change      #################
        self.speed_change_interval = 1
        self.speed_change_timer = 0.0

        self.min_speed = 0.2
        self.max_speed = 0.2

        self.fish_phase = 0.0

    ################       Net        #################
    def GenerateNet(self):
        center_x, center_y = self.net["center"]
        for x in range(center_x - 1, center_x + 2, 2):
            for y in range(center_y -1, center_y + 2):
                self.net["positions"].append((x, y))

    def MoveNet(self, dy):
        new_positions = []
        for position in self.net["positions"]:
            new_y = position[1] + dy

            if new_y < 0 or new_y > 7:
                return
            else:
                position = (position[0], new_y)
            new_positions.append(position)

        self.net["positions"] = new_positions
        # Update net center
        self.net["center"] = (
            self.net["center"][0],
            self.net["center"][1] + dy
        )
    ####################################################
    @staticmethod
    def Clamp(value, min_value, max_value):
        return max(min_value, min(value, max_value))

    #################       Fish      ##################
    def GetFishCenter(self):
        x_sum = sum(pos[0] for pos in self.fish["raw_positions"])
        y_sum = sum(pos[1] for pos in self.fish["raw_positions"])
        count = len(self.fish["positions"])
        return (x_sum / count, y_sum / count)

    def GetFishRadius(self):
        count = len(self.fish["positions"])
        return count / 2.0

    def UpdateFish(self, dt):
        fish_length = len(self.fish["positions"])

        center_y = 3.5
        altitude = (8 - fish_length) / 2

        # Random speed changes
        self.speed_change_timer += dt

        if self.speed_change_timer >= self.speed_change_interval:
            self.speed_change_timer = 0.0
            self.fish["speed"] = random.uniform(
                self.min_speed,
                self.max_speed
            )

        # Accumulate phase instead of using total game time
        omega = self.fish["speed"] * math.pi / 2
        self.fish_phase += omega * dt

        new_center_y = center_y + altitude * math.sin(
            self.fish_phase
        )

        top_y = round(new_center_y - (fish_length - 1) / 2)
        top_y = self.Clamp(top_y, 0, 8 - fish_length)

        self.fish["positions"] = [
            (3, top_y + i)
            for i in range(fish_length)
        ]

        self.fish["raw_positions"] = [
            (3, new_center_y + i - (fish_length - 1) / 2)
            for i in range(fish_length)
        ]


    ####################################################


    ################       Bar       ###################
    def UpdateBar(self, dt):
        y = self.net["center"][1]
        area = [y-1, y, y+1]
        is_in_area = False

        for position in self.fish["positions"]:
            if position[1] in area:
                is_in_area = True
            else:
                is_in_area = False
                break

        if is_in_area:
            self.bar += self.bar_fill_speed * dt
        else:
            self.bar -= self.bar_deplete_speed * dt


        self.bar = self.Clamp(self.bar, 0.0, 1.0)

    def RenderBar(self):
        bar_height = math.floor(self.bar * 8)
        for y in range(bar_height):
            if 0 <= bar_height <= 2:
                RED = (255, 0, 0)
                LEDMatrixPainter.draw_pixel(7, 7 - y, RED)
            elif 2 < bar_height <= 5:
                YELLOW = (255, 255, 0)
                LEDMatrixPainter.draw_pixel(7, 7 - y, YELLOW)
            else:
                GREEN = (0, 255, 0)
                LEDMatrixPainter.draw_pixel(7, 7 - y, GREEN)    
    ####################################################

    def Move(self, dx, dy):
        self.MoveNet(dy)

    def Update(self, dt, button_pressed):
        if not self.finished:
            self.timer += dt

            self.UpdateFish(dt)
            self.UpdateBar(dt)

            if self.timer >= self.GAME_DURATION:
                self.finished = True
                self.won = False

            if self.bar >= 1.0:
                self.finished = True
                self.won = True

    def Draw(self):
        LEDMatrixPainter.draw_pixels(self.background)

        for position in self.fish["positions"]:
            LEDMatrixPainter.draw_pixel(position[0], position[1], (0, 255, 0))

        for position in self.net["positions"]:
            LEDMatrixPainter.draw_pixel(position[0], position[1], (255, 0, 0))

        self.RenderBar()

    def GetResultText(self):
        if self.won:
            return "You won!"
        else:
            return "Time's up!"