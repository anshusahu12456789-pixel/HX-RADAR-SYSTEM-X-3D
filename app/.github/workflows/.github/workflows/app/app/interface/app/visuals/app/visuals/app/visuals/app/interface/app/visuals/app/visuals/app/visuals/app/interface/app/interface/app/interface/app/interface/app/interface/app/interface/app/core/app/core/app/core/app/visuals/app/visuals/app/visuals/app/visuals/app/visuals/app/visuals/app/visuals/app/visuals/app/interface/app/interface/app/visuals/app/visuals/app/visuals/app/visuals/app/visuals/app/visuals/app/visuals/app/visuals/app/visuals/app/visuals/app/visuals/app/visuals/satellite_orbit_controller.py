from math import sin, cos, radians


class SatelliteOrbitController:
    def __init__(self):
        self.orbit_radius = 3.2
        self.orbit_speed = 12.0
        self.orbit_angle = 0.0
        self.inclination = 25.0
        self.paused = False

    def update(self, delta_time):
        if self.paused:
            return

        self.orbit_angle = (
            self.orbit_angle + self.orbit_speed * delta_time
        ) % 360.0

    def get_position(self):
        angle = radians(self.orbit_angle)
        tilt = radians(self.inclination)

        x = self.orbit_radius * cos(angle)
        y = self.orbit_radius * sin(angle) * cos(tilt)
        z = self.orbit_radius * sin(angle) * sin(tilt)

        return x, y, z

    def set_speed(self, speed):
        self.orbit_speed = max(0.0, min(float(speed), 90.0))

    def pause(self):
        self.paused = True

    def resume(self):
        self.paused = False

    def reset(self):
        self.orbit_angle = 0.0
        self.paused = False
