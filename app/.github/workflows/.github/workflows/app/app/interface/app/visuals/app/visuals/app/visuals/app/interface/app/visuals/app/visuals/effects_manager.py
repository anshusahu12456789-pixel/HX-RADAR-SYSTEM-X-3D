class EffectsManager:

    EFFECTS = {
        "Military": {
            "glow": "#00ff66",
            "background": "#020b07",
            "grid": "#07552c",
            "trail": "#00ff99"
        },

        "Thermal": {
            "glow": "#ff4500",
            "background": "#160603",
            "grid": "#8b2500",
            "trail": "#ff9900"
        },

        "Robotic": {
            "glow": "#00d9ff",
            "background": "#020817",
            "grid": "#075080",
            "trail": "#2878ff"
        }
    }

    def __init__(self):
        self.current_effect = "Military"

    def set_effect(self, effect_name):

        if effect_name in self.EFFECTS:
            self.current_effect = effect_name

    def get_effect(self):

        return self.EFFECTS[
            self.current_effect
        ]

    def get_glow_color(self):

        return self.get_effect()["glow"]
