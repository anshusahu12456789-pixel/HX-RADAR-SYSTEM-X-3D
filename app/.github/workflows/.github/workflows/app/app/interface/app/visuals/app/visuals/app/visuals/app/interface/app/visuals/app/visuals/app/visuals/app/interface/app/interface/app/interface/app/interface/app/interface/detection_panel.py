from PySide6.QtWidgets import QWidget, QGridLayout, QLabel


class DetectionPanel(QWidget):

    def __init__(self):
        super().__init__()

        layout = QGridLayout(self)

        self.angle_value = QLabel("-- °")
        self.distance_value = QLabel("-- cm")
        self.status_value = QLabel("WAITING")

        self.create_item(layout, "RADAR ANGLE", self.angle_value, 0)
        self.create_item(layout, "DISTANCE", self.distance_value, 1)
        self.create_item(layout, "DETECTION", self.status_value, 2)

    def create_item(self, layout, title, value, column):

        heading = QLabel(title)

        style = """
            QLabel {
                color: #00eaff;
                background-color: #091820;
                border: 1px solid #087b90;
                padding: 8px;
                font-weight: bold;
            }
        """

        heading.setStyleSheet(style)
        value.setStyleSheet(style)

        layout.addWidget(heading, 0, column)
        layout.addWidget(value, 1, column)

    def update_reading(self, angle, distance, status):

        self.angle_value.setText(f"{angle:.1f} °")
        self.distance_value.setText(f"{distance:.1f} cm")
        self.status_value.setText(status.upper())
