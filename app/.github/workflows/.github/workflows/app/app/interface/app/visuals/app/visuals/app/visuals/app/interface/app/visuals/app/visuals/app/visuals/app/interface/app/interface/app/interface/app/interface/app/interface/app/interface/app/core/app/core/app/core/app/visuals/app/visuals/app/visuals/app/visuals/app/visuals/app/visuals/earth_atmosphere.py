import math


class EarthAtmosphere:

    def __init__(self):

        self.glow_intensity = 0.7
        self.cloud_rotation = 0.0
        self.atmosphere_rotation = 0.0

        self.animation_speed = 1.0
        self.enabled = True

    def update(self, delta_time):

        if not self.enabled:
            return

        self.cloud_rotation += (
            2.0 * self.animation_speed * delta_time
        )

        self.atmosphere_rotation += (
            0.5 * self.animation_speed * delta_time
        )

        self.cloud_rotation %= 360
        self.atmosphere_rotation %= 360

    def get_effect_state(self):

        pulse = 0.9 + 0.1 * math.sin(
            math.radians(self.atmosphere_rotation * 4)
        )

        return {
            "glow": self.glow_intensity * pulse,
            "cloud_rotation": self.cloud_rotation,
            "atmosphere_rotation": self.atmosphere_rotation
        }

    def set_glow(self, value):

        self.glow_intensity = max(
            0.0, min(float(value), 1.5)
        )

    def set_speed(self, value):

        self.animation_speed = max(
            0.0, min(float(value), 5.0)
        )

    def enable(self, enabled):

        self.enabled = bool(enabled)
