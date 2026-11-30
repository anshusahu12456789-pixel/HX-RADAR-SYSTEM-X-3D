import math


class OrbitPhysics:

    def __init__(self):

        self.orbit_radius = 2.0
        self.orbit_speed = 15.0
        self.orbit_angle = 0.0

        self.inclination = 25.0
        self.earth_rotation = 0.0

    def update(self, delta_time):

        self.orbit_angle += (
            self.orbit_speed * delta_time
        )

        self.earth_rotation += (
            8.0 * delta_time
        )

        self.orbit_angle %= 360
        self.earth_rotation %= 360

    def get_satellite_position(self):

        angle = math.radians(self.orbit_angle)
        inclination = math.radians(self.inclination)

        x = self.orbit_radius * math.cos(angle)

        y = (
            self.orbit_radius
            * math.sin(angle)
            * math.cos(inclination)
        )

        z = (
            self.orbit_radius
            * math.sin(angle)
            * math.sin(inclination)
        )

        return x, y, z

    def set_orbit_speed(self, speed):

        self.orbit_speed = max(
            0.0, min(float(speed), 100.0)
        )

    def set_orbit_radius(self, radius):

        self.orbit_radius = max(
            1.2, min(float(radius), 5.0)
        )

    def reset(self):

        self.orbit_angle = 0.0
        self.earth_rotation = 0.0
