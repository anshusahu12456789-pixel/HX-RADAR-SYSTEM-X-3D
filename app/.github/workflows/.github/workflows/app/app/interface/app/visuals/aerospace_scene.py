from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PySide6.QtCore import Qt


class AerospaceScene(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        title = QLabel("AEROSPACE 3D DISPLAY")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title.setStyleSheet("""
            color: #00eaff;
            font-size: 22px;
            font-weight: bold;
        """)

        layout.addWidget(title)

        self.setStyleSheet("""
            background-color: #02070d;
            border: 2px solid #00eaff;
            border-radius: 12px;
        """)
