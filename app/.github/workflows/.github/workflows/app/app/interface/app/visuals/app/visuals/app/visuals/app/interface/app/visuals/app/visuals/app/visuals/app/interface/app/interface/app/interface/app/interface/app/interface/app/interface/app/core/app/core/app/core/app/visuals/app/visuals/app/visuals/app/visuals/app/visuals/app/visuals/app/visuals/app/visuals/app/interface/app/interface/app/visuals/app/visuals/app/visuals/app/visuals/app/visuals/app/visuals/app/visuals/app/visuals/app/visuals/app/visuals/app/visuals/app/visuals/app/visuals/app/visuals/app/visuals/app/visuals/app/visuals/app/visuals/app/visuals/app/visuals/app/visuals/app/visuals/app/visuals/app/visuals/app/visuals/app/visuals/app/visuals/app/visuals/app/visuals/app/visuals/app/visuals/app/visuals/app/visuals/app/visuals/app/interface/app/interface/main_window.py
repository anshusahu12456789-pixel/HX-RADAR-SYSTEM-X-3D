from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel
)
from PySide6.QtCore import Qt

from app.interface.earth_dashboard_panel import EarthDashboardPanel


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("HS RADAR SYSTEM X 3D")
        self.resize(1440, 900)
        self.setMinimumSize(1000, 650)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #020712;
            }

            QLabel {
                color: #00eaff;
                font-family: Arial;
            }
        """)

        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(12, 12, 12, 12)
        main_layout.setSpacing(10)

        # Top system header
        header = QHBoxLayout()

        title = QLabel("HS RADAR SYSTEM X")
        title.setStyleSheet("""
            font-size: 25px;
            font-weight: bold;
            color: #00eaff;
        """)

        status = QLabel("3D AEROSPACE MONITORING")
        status.setAlignment(Qt.AlignRight | Qt.AlignVCenter)

        header.addWidget(title)
        header.addStretch()
        header.addWidget(status)

        main_layout.addLayout(header)

        # Main Earth and satellite display
        self.earth_panel = EarthDashboardPanel()
        main_layout.addWidget(self.earth_panel, 1)

        # Bottom status
        footer = QLabel(
            "SYSTEM INITIALIZATION | VISUALIZATION MODE"
        )
        footer.setAlignment(Qt.AlignCenter)

        main_layout.addWidget(footer)

    def closeEvent(self, event):
        self.earth_panel.cleanup()
        event.accept()
