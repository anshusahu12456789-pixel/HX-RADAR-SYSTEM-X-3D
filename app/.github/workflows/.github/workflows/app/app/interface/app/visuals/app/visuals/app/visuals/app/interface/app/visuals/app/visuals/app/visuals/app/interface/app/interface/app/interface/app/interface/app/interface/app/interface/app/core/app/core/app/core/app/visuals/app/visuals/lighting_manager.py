class LightingManager:

    def __init__(self):

        self.ambient_strength = 0.25
        self.sunlight_strength = 1.0
        self.specular_strength = 0.8

        self.atmosphere_strength = 0.6
        self.glow_strength = 1.0

        self.lighting_enabled = True

    def set_ambient(self, value):
        self.ambient_strength = max(
            0.0, min(float(value), 1.0)
        )

    def set_sunlight(self, value):
        self.sunlight_strength = max(
            0.0, min(float(value), 2.0)
        )

    def set_specular(self, value):
        self.specular_strength = max(
            0.0, min(float(value), 2.0)
        )

    def set_atmosphere(self, value):
        self.atmosphere_strength = max(
            0.0, min(float(value), 1.0)
        )

    def set_glow(self, value):
        self.glow_strength = max(
            0.0, min(float(value), 2.0)
        )

    def enable_lighting(self, enabled):
        self.lighting_enabled = bool(enabled)
