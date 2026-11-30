import math


class SatelliteOrientation:
    def __init__(self):
        self.heading = 0.0
        self.pitch = 0.0
        self.roll = 0.0

    def update_from_position(self, x, y, z):
        # Calculate orbital heading
        self.heading = math.degrees(
            math.atan2(z, x)
        )

        # Calculate elevation angle
        horizontal = math.sqrt(x * x + z * z)

        self.pitch = math.degrees(
            math.atan2(y, horizontal)
        )

        # Smooth, subtle orbital roll
        self.roll = math.sin(
            math.radians(self.heading)
        ) * 8.0

        return self.get_rotation()

    def get_rotation(self):
        return {
            "heading": self.heading,
            "pitch": self.pitch,
            "roll": self.roll
        }

    def reset(self):
        self.heading = 0.0
        self.pitch = 0.0
        self.roll = 0.0
