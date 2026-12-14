import random
import time

from UI.LEDMatrixPainter import LEDMatrixPainter


class SceneTransition:

    BLOCK_SIZE = 2
    GRID_SIZE = 4
    BLOCK_COUNT = 16

    TRANSITION_COLOR = (100, 100, 100)

    MESSAGE_COLOR = (255, 255, 255)
    MESSAGE_SPEED = 0.2

    def __init__(self):
        self.is_transitioning = False

        self.transition_duration = 1.0
        self.start_delay = 0.2
        self.middle_pause = 0.3

        self.transition_start_time = 0
        self.block_order = []

        self.scene_switch_pending = False
        self.scene_switched = False

        self.result_message = None
        self.message_finished = False

        self.phase = "idle"
        self.phase_start_time = 0

    def StartTransition(self, result_message=None):
        self.is_transitioning = True
        self.transition_start_time = time.perf_counter()

        self.scene_switch_pending = False
        self.scene_switched = False

        self.result_message = result_message
        self.message_finished = False

        self.block_order = list(range(self.BLOCK_COUNT))
        random.shuffle(self.block_order)

        self.phase = "delay"
        self.phase_start_time = self.transition_start_time

    def ShouldSwitchScene(self):
        if self.scene_switch_pending:
            self.scene_switch_pending = False
            return True

        return False

    def ShowMessage(self):
        from Runtime.ToolObjects import ToolObjects

        ToolObjects.sense.show_message(
            self.result_message,
            scroll_speed=self.MESSAGE_SPEED,
            text_colour=self.MESSAGE_COLOR,
            back_colour=self.TRANSITION_COLOR
        )

    def Update(self):
        if not self.is_transitioning:
            return

        current_time = time.perf_counter()
        elapsed = current_time - self.phase_start_time

        half_duration = self.transition_duration / 2

        if self.phase == "delay":
            if elapsed >= self.start_delay:
                self.phase = "cover"
                self.phase_start_time = current_time

        elif self.phase == "cover":
            if elapsed >= half_duration:
                self.phase = "message" if self.result_message else "pause"
                self.phase_start_time = current_time

                if not self.scene_switched:
                    self.scene_switch_pending = True
                    self.scene_switched = True

        elif self.phase == "message":
            # Blocking message display
            self.ShowMessage()

            self.message_finished = True
            self.phase = "pause"

            # Reset timer after message finishes
            self.phase_start_time = time.perf_counter()

        elif self.phase == "pause":
            if elapsed >= self.middle_pause:
                self.phase = "reveal"
                self.phase_start_time = current_time

        elif self.phase == "reveal":
            if elapsed >= half_duration:
                self.phase = "idle"
                self.is_transitioning = False

    def Draw(self):
        if not self.is_transitioning:
            return

        half_duration = self.transition_duration / 2
        elapsed = time.perf_counter() - self.phase_start_time

        if self.phase == "delay":
            return

        elif self.phase == "cover":
            progress = min(1.0, elapsed / half_duration)
            visible_count = int(progress * self.BLOCK_COUNT)
            active_blocks = self.block_order[:visible_count]

        elif self.phase in ("message", "pause"):
            active_blocks = self.block_order

        elif self.phase == "reveal":
            progress = min(1.0, elapsed / half_duration)
            removed_count = int(progress * self.BLOCK_COUNT)
            active_blocks = self.block_order[removed_count:]

        else:
            return

        for block in active_blocks:
            block_x = (block % self.GRID_SIZE) * self.BLOCK_SIZE
            block_y = (block // self.GRID_SIZE) * self.BLOCK_SIZE

            for y in range(self.BLOCK_SIZE):
                for x in range(self.BLOCK_SIZE):
                    LEDMatrixPainter.draw_pixel(
                        block_x + x,
                        block_y + y,
                        self.TRANSITION_COLOR
                    )