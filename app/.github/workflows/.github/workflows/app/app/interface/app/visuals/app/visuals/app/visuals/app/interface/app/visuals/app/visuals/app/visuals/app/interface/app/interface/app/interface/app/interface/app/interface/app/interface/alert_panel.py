from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel


class AlertPanel(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        self.title = QLabel("SYSTEM ALERTS")
        self.message = QLabel("SYSTEM READY — WAITING FOR DATA")

        self.title.setStyleSheet("""
            color: #00ffcc;
            font-size: 16px;
            font-weight: bold;
            padding: 6px;
        """)

        self.message.setStyleSheet("""
            color: #ffffff;
            background-color: #101b20;
            border: 1px solid #087b65;
            padding: 12px;
        """)

        layout.addWidget(self.title)
        layout.addWidget(self.message)

    def show_alert(self, message, level="info"):

        colors = {
            "info": "#00eaff",
            "warning": "#ffb000",
            "danger": "#ff3333",
            "success": "#00ff66"
        }

        color = colors.get(level.lower(), "#00eaff")

        self.message.setText(message)
        self.message.setStyleSheet(f"""
            color: {color};
            background-color: #101b20;
            border: 1px solid {color};
            padding: 12px;
            font-weight: bold;
        """)
