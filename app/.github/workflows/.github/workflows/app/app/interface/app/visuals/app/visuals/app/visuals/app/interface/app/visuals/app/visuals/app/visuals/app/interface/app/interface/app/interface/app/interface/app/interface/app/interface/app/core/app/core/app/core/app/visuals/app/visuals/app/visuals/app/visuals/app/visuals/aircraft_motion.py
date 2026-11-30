import math


class AircraftMotion:

    def __init__(self):

        self.position_x = 0.0
        self.position_y = 0.0
        self.position_z = 0.0

        self.heading = 0.0
        self.pitch = 0.0
        self.bank = 0.0

        self.speed = 1.0
        self.animation_time = 0.0

    def update(self, delta_time):

        self.animation_time += delta_time

        self.heading = (
            self.heading + 5.0 * delta_time
        ) % 360

        self.bank = 12.0 * math.sin(
            self.animation_time * 0.7
        )

        self.pitch = 3.0 * math.sin(
            self.animation_time * 0.5
        )

        self.position_x = (
            math.sin(self.animation_time * 0.3) * 0.4
        )

        self.position_y = (
            math.sin(self.animation_time * 0.5) * 0.15
        )

    def set_speed(self, speed):

        self.speed = max(
            0.0, min(float(speed), 5.0)
        )

    def get_transform(self):

        return {
            "position": (
                self.position_x,
                self.position_y,
                self.position_z
            ),
            "heading": self.heading,
            "pitch": self.pitch,
            "bank": self.bank
        }

    def reset(self):

        self.position_x = 0.0
        self.position_y = 0.0
        self.position_z = 0.0

        self.heading = 0.0
        self.pitch = 0.0
        self.bank = 0.0
        self.animation_time = 0.0
