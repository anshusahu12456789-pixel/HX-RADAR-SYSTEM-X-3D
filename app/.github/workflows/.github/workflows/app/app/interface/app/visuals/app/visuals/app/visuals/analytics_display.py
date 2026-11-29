from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PySide6.QtCore import Qt


class AnalyticsDisplay(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        title = QLabel("RADAR ANALYTICS")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title.setStyleSheet("""
            color: #00d9ff;
            font-size: 22px;
            font-weight: bold;
        """)

        layout.addWidget(title)

        self.setStyleSheet("""
            background-color: #06101a;
            border: 2px solid #00d9ff;
            border-radius: 12px;
        """)
