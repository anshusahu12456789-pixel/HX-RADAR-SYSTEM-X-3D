from PySide6.QtWidgets import QWidget, QHBoxLayout, QLabel
from PySide6.QtCore import QTimer, QTime


class MissionClock(QWidget):

    def __init__(self):
        super().__init__()

        self.elapsed_seconds = 0

        layout = QHBoxLayout(self)

        self.clock_label = QLabel("TIME: --:--:--")
        self.mission_label = QLabel("MISSION: 00:00:00")

        style = """
            QLabel {
                color: #00ffcc;
                background-color: #07151c;
                border: 1px solid #087b90;
                padding: 8px;
                font-weight: bold;
            }
        """

        self.clock_label.setStyleSheet(style)
        self.mission_label.setStyleSheet(style)

        layout.addWidget(self.clock_label)
        layout.addWidget(self.mission_label)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_clock)
        self.timer.start(1000)

        self.update_clock()

    def update_clock(self):

        self.clock_label.setText(
            "TIME: " + QTime.currentTime().toString("HH:mm:ss")
        )

        self.elapsed_seconds += 1

        hours = self.elapsed_seconds // 3600
        minutes = (self.elapsed_seconds % 3600) // 60
        seconds = self.elapsed_seconds % 60

        self.mission_label.setText(
            f"MISSION: {hours:02d}:{minutes:02d}:{seconds:02d}"
        )

    def reset_mission_timer(self):

        self.elapsed_seconds = 0
        self.update_clock()
