from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QLabel
)
from PySide6.QtCore import Qt

from app.interface.earth_dashboard_panel import EarthDashboardPanel
from app.interface.radar_panel import RadarPanel
from app.interface.fighter_jet_panel import FighterJetPanel


class AerospaceDashboard(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setObjectName("aerospaceDashboard")

        self.setStyleSheet("""
            QWidget#aerospaceDashboard {
                background-color: #030914;
            }

            QLabel#dashboardTitle {
                color: #42d9ff;
                font-size: 21px;
                font-weight: bold;
                padding: 10px;
            }
        """)

        root = QVBoxLayout(self)
        root.setContentsMargins(10, 10, 10, 10)
        root.setSpacing(10)

        title = QLabel("HS RADAR SYSTEM X 3D")
        title.setObjectName("dashboardTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        root.addWidget(title)

        panels = QHBoxLayout()
        panels.setSpacing(10)

        self.earth_panel = EarthDashboardPanel(self)
        self.radar_panel = RadarPanel(self)
        self.fighter_panel = FighterJetPanel(self)

        panels.addWidget(self.earth_panel, 1)
        panels.addWidget(self.radar_panel, 1)
        panels.addWidget(self.fighter_panel, 1)

        root.addLayout(panels, 1)
