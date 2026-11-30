from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QPushButton,
    QLabel
)


class DashboardControls(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setObjectName("dashboardControls")

        self.setStyleSheet("""
            QWidget#dashboardControls {
                background-color: #071321;
                border: 1px solid #174568;
                border-radius: 10px;
            }

            QLabel {
                color: #8bdcff;
                font-size: 13px;
                font-weight: bold;
            }

            QPushButton {
                color: white;
                border: none;
                border-radius: 7px;
                padding: 10px 16px;
                font-weight: bold;
            }

            QPushButton:hover {
                border: 1px solid white;
            }
        """)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 8, 10, 8)
        layout.setSpacing(8)

        layout.addWidget(QLabel("AIRCRAFT"))

        self.pause_button = self._button(
            "PAUSE", "#8055d9"
        )

        self.resume_button = self._button(
            "RESUME", "#008cce"
        )

        self.reset_button = self._button(
            "RESET", "#d17a00"
        )

        layout.addWidget(self.pause_button)
        layout.addWidget(self.resume_button)
        layout.addWidget(self.reset_button)

        layout.addStretch()

        layout.addWidget(QLabel("RADAR"))

        self.auto_button = self._button(
            "AUTO SCAN", "#008f52"
        )

        self.manual_button = self._button(
            "MANUAL", "#d66b00"
        )

        self.stop_button = self._button(
            "STOP", "#c62828"
        )

        layout.addWidget(self.auto_button)
        layout.addWidget(self.manual_button)
        layout.addWidget(self.stop_button)

    def _button(self, text, color):
        button = QPushButton(text)
        button.setStyleSheet(
            f"background-color: {color};"
        )
        button.setMinimumHeight(36)
        return button
