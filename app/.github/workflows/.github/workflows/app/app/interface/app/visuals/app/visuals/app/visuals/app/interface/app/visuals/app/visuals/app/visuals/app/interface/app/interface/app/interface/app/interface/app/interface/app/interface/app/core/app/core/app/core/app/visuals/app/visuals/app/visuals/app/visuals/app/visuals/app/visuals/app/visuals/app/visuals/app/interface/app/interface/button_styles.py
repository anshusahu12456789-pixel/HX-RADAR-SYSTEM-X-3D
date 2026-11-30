class ButtonStyles:

    COLORS = {
        "left": "#087FAD",
        "centre": "#7146BA",
        "right": "#1264C8",

        "auto": "#087B45",
        "manual": "#B66B0A",
        "stop": "#A52A2A",

        "led": "#B8860B",
        "buzzer": "#8E44AD",
        "connect": "#087B45",
        "disconnect": "#A52A2A"
    }

    @staticmethod
    def get_style(color):

        return f"""
            QPushButton {{
                background-color: {color};
                color: white;
                border: 1px solid #00E6FF;
                border-radius: 7px;
                padding: 10px;
                font-weight: bold;
            }}

            QPushButton:hover {{
                border: 2px solid white;
            }}

            QPushButton:pressed {{
                background-color: #172A35;
            }}
        """

    @classmethod
    def style_for(cls, button, control):

        color = cls.COLORS.get(
            control.lower(),
            "#087FAD"
        )

        button.setStyleSheet(
            cls.get_style(color)
        )
