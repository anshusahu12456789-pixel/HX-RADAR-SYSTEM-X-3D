from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PySide6.QtCore import Qt


class MainInterface(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        title = QLabel("HS RADAR SYSTEM X 3D")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title.setStyleSheet("""
            color: #00ff88;
            font-size: 28px;
            font-weight: bold;
        """)

        layout.addWidget(title)

        self.setStyleSheet("""
            background-color: #050b08;
        """)
