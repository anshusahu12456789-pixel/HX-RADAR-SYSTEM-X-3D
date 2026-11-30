from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QFrame
)

from PySide6.QtCore import Qt

from app.visuals.earth_dashboard_widget import EarthDashboardWidget


class EarthDashboardPanel(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setStyleSheet("""
            QWidget {
                background-color: #030914;
                color: #00eaff;
            }

            QLabel {
                color: #00eaff;
                font-size: 15px;
                font-weight: bold;
                padding: 8px;
            }

            QFrame {
                border: 1px solid #087caa;
                border-radius: 8px;
            }
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(6)

        title = QLabel("EARTH & SATELLITE MONITOR")
        title.setAlignment(Qt.AlignCenter)

        self.scene_frame = QFrame()
        self.scene_frame.setMinimumSize(420, 320)

        scene_layout = QVBoxLayout(self.scene_frame)
        scene_layout.setContentsMargins(0, 0, 0, 0)

        self.earth_widget = EarthDashboardWidget()
        scene_layout.addWidget(self.earth_widget)

        layout.addWidget(title)
        layout.addWidget(self.scene_frame, 1)

    def cleanup(self):
        self.earth_widget.cleanup()
