from PySide6.QtWidgets import QWidget, QHBoxLayout, QPushButton


class ThemeSelector(QWidget):

    def __init__(self, theme_manager, on_theme_changed):
        super().__init__()

        self.theme_manager = theme_manager
        self.on_theme_changed = on_theme_changed

        layout = QHBoxLayout(self)

        themes = [
            ("MILITARY", "Military", "#087b45"),
            ("THERMAL", "Thermal", "#b94316"),
            ("ROBOTIC", "Robotic", "#075f9e")
        ]

        for label, theme, color in themes:

            button = QPushButton(label)
            button.setMinimumHeight(38)

            button.setStyleSheet(f"""
                QPushButton {{
                    background-color: {color};
                    color: white;
                    font-weight: bold;
                    border-radius: 7px;
                    padding: 8px;
                }}
            """)

            button.clicked.connect(
                lambda checked=False, name=theme:
                self.change_theme(name)
            )

            layout.addWidget(button)

    def change_theme(self, theme):

        self.theme_manager.set_theme(theme)
        self.on_theme_changed(theme)
