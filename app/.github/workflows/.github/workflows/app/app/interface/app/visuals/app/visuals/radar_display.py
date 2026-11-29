from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PySide6.QtCore import Qt


class RadarDisplay(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        title = QLabel("TACTICAL RADAR")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title.setStyleSheet("""
            color: #00ff66;
            font-size: 22px;
            font-weight: bold;
        """)

        layout.addWidget(title)

        self.setStyleSheet("""
            background-color: #020a06;
            border: 2px solid #00ff66;
            border-radius: 12px;
        """)
