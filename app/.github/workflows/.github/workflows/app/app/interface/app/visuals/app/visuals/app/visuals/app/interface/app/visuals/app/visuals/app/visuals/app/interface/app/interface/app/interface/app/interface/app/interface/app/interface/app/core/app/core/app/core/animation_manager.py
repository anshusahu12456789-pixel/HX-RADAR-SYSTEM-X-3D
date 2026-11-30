class AnimationManager:

    def __init__(self):

        self.earth_rotation_speed = 8.0
        self.satellite_orbit_speed = 15.0
        self.aircraft_rotation_speed = 10.0

        self.radar_sweep_speed = 2.0

        self.camera_zoom = 1.0
        self.glow_intensity = 1.0

        self.animations_enabled = True

    def set_earth_speed(self, speed):
        self.earth_rotation_speed = max(
            0.0, min(float(speed), 50.0)
        )

    def set_satellite_speed(self, speed):
        self.satellite_orbit_speed = max(
            0.0, min(float(speed), 100.0)
        )

    def set_aircraft_speed(self, speed):
        self.aircraft_rotation_speed = max(
            0.0, min(float(speed), 50.0)
        )

    def set_zoom(self, zoom):
        self.camera_zoom = max(
            0.5, min(float(zoom), 2.5)
        )

    def set_glow(self, intensity):
        self.glow_intensity = max(
            0.0, min(float(intensity), 2.0)
        )

    def enable_animations(self, enabled):
        self.animations_enabled = bool(enabled)
