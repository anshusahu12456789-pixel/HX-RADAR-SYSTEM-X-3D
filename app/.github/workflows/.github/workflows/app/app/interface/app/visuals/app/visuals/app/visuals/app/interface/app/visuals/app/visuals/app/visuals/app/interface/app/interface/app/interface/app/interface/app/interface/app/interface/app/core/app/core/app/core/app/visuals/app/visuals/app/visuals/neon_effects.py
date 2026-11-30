class NeonEffects:

    def __init__(self):

        self.glow_enabled = True
        self.glow_intensity = 1.0
        self.transparency = 0.8
        self.pulse_speed = 1.0

        self.themes = {
            "military": {
                "primary": (0.0, 1.0, 0.35),
                "secondary": (0.1, 0.7, 0.3),
                "background": (0.01, 0.05, 0.03)
            },

            "thermal": {
                "primary": (1.0, 0.25, 0.0),
                "secondary": (1.0, 0.55, 0.05),
                "background": (0.08, 0.02, 0.01)
            },

            "robotic": {
                "primary": (0.0, 0.85, 1.0),
                "secondary": (0.2, 0.4, 1.0),
                "background": (0.01, 0.03, 0.09)
            }
        }

        self.active_theme = "military"

    def set_theme(self, theme):

        theme = theme.lower()

        if theme in self.themes:
            self.active_theme = theme

    def get_theme(self):

        return self.themes[self.active_theme]

    def set_glow_intensity(self, value):

        self.glow_intensity = max(
            0.0, min(float(value), 2.0)
        )

    def set_pulse_speed(self, value):

        self.pulse_speed = max(
            0.1, min(float(value), 5.0)
        )

    def enable_glow(self, enabled):

        self.glow_enabled = bool(enabled)
