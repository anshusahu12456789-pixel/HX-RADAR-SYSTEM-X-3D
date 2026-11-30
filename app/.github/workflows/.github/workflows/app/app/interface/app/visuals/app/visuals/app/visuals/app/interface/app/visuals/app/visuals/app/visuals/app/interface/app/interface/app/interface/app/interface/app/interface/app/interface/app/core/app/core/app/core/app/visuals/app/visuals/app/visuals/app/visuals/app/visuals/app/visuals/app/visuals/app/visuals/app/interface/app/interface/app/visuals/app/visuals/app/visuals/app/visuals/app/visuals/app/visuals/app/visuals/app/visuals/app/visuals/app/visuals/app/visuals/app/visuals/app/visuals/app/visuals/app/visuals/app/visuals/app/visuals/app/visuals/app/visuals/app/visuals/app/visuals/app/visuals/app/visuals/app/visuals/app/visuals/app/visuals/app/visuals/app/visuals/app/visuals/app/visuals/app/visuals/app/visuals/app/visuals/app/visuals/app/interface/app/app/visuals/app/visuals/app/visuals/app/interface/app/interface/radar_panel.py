from PySide6.QtWidgets import (
    QFrame,
    QVBoxLayout,
    QLabel
)

from PySide6.QtCore import Qt

from app.visuals.radar_3d import Radar3D


class RadarPanel(QFrame):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setObjectName("radarPanel")

        self.setStyleSheet("""
            QFrame#radarPanel {
                background-color: #06140f;
                border: 1px solid #00ff88;
                border-radius: 12px;
            }

            QLabel {
                color: #00ff99;
                background: transparent;
                border: none;
                font-size: 15px;
                font-weight: bold;
                padding: 8px;
            }
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(6)

        self.title = QLabel("3D NEON RADAR")
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.radar_display = Radar3D(self)
        self.radar_display.setMinimumSize(280, 220)

        layout.addWidget(self.title)
        layout.addWidget(self.radar_display, 1)
