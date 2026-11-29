class ThemeManager:

    THEMES = {
        "Military": {
            "background": "#050b08",
            "primary": "#00ff66",
            "secondary": "#00cc88",
            "text": "#d5ffe5"
        },

        "Thermal": {
            "background": "#160603",
            "primary": "#ff4500",
            "secondary": "#ff9900",
            "text": "#ffe0c2"
        },

        "Robotic": {
            "background": "#020817",
            "primary": "#00d9ff",
            "secondary": "#2878ff",
            "text": "#d5f7ff"
        }
    }

    def __init__(self):
        self.current_theme = "Military"

    def set_theme(self, theme_name):
        if theme_name in self.THEMES:
            self.current_theme = theme_name

    def get_theme(self):
        return self.THEMES[self.current_theme]
