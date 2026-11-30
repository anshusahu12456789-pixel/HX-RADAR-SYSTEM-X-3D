class SatelliteMotion:

    def __init__(self):

        self.body_rotation = 0.0
        self.panel_rotation = 0.0
        self.animation_speed = 1.0

        self.panels_extended = True
        self.enabled = True

    def update(self, delta_time):

        if not self.enabled:
            return

        self.body_rotation += (
            8.0 * self.animation_speed * delta_time
        )

        self.panel_rotation += (
            1.5 * self.animation_speed * delta_time
        )

        self.body_rotation %= 360
        self.panel_rotation %= 360

    def get_rotation(self):

        return {
            "body": self.body_rotation,
            "panels": self.panel_rotation
        }

    def set_speed(self, speed):

        self.animation_speed = max(
            0.0, min(float(speed), 5.0)
        )

    def enable(self, enabled):

        self.enabled = bool(enabled)

    def extend_panels(self, extended):

        self.panels_extended = bool(extended)
