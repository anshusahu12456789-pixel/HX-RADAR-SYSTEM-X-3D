from PySide6.QtWidgets import QWidget, QHBoxLayout, QLabel


class SystemInfo(QWidget):

    def __init__(self):
        super().__init__()

        layout = QHBoxLayout(self)

        self.mode_label = QLabel("MODE: AUTO")
        self.theme_label = QLabel("THEME: MILITARY")
        self.mission_label = QLabel("SYSTEM: STANDBY")

        style = """
            QLabel {
                color: #00ff99;
                background-color: #101b20;
                border: 1px solid #087b65;
                padding: 8px;
                font-weight: bold;
            }
        """

        for label in (
            self.mode_label,
            self.theme_label,
            self.mission_label
        ):
            label.setStyleSheet(style)
            layout.addWidget(label)

    def set_mode(self, mode):
        self.mode_label.setText(f"MODE: {mode.upper()}")

    def set_theme(self, theme):
        self.theme_label.setText(f"THEME: {theme.upper()}")

    def set_mission_status(self, status):
        self.mission_label.setText(
            f"SYSTEM: {status.upper()}"
  )
