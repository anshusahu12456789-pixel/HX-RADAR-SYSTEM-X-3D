import math


class FighterJetAnimation:
    def __init__(self):
        self.time = 0.0

        self.position = [0.0, 0.0, 0.0]

        self.heading = 0.0
        self.pitch = 0.0
        self.roll = 0.0

        self.forward_speed = 0.8
        self.vertical_range = 0.25
        self.banking_range = 12.0

        self.paused = False

    def update(self, delta_time):
        if self.paused:
            return

        self.time += delta_time

        self.position[0] = (
            math.sin(self.time * 0.35) * 0.8
        )

        self.position[1] = (
            math.sin(self.time * 0.7)
            * self.vertical_range
        )

        self.position[2] = (
            math.cos(self.time * 0.35) * 0.5
        )

        self.heading = (
            math.sin(self.time * 0.35) * 18.0
        )

        self.pitch = (
            math.cos(self.time * 0.7) * 5.0
        )

        self.roll = (
            math.sin(self.time * 0.5)
            * self.banking_range
        )

    def get_transform(self):
        return {
            "position": tuple(self.position),
            "heading": self.heading,
            "pitch": self.pitch,
            "roll": self.roll
        }

    def pause(self):
        self.paused = True

    def resume(self):
        self.paused = False

    def reset(self):
        self.time = 0.0
        self.position = [0.0, 0.0, 0.0]
        self.heading = 0.0
        self.pitch = 0.0
        self.roll = 0.0
