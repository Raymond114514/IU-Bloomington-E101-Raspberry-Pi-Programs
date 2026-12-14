from Runtime.ToolObjects import ToolObjects

class InputManager:

    @classmethod
    def GetInput(cls):
        movement = (0, 0)
        clicked = False

        for event in ToolObjects.sense.stick.get_events():
            if event.action != "pressed":
                continue

            if event.direction == "left":
                movement = (-1, 0)
            elif event.direction == "right":
                movement = (1, 0)
            elif event.direction == "up":
                movement = (0, -1)
            elif event.direction == "down":
                movement = (0, 1)
            elif event.direction == "middle":
                clicked = True

        return movement, clicked