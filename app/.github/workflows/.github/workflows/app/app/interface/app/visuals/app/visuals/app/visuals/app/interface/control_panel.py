from PySide6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel


class ControlPanel(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        title = QLabel("FLIGHT CONTROL PANEL")
        title.setStyleSheet("""
            color: #00eaff;
            font-size: 22px;
            font-weight: bold;
        """)

        layout.addWidget(title)

        controls = [
            ("LEFT", "#00cfff"),
            ("CENTRE", "#a855f7"),
            ("RIGHT", "#2878ff"),
            ("AUTO SCAN", "#00cc66"),
            ("MANUAL", "#ff9900"),
            ("STOP", "#ff3333"),
        ]

        for name, color in controls:
            button = QPushButton(name)
            button.setMinimumHeight(42)
            button.setStyleSheet(f"""
                QPushButton {{
                    background-color: {color};
                    color: white;
                    font-size: 15px;
                    font-weight: bold;
                    border-radius: 8px;
                }}
            """)
            layout.addWidget(button)

        self.setStyleSheet("background-color: #07111b;")
