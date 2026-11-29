from PySide6.QtCore import QObject, Signal


class RadarData(QObject):

    data_updated = Signal(float, float, str)

    def __init__(self):
        super().__init__()

        self.angle = 0.0
        self.distance = 0.0
        self.status = "WAITING"

    def update_data(self, angle, distance, status):

        self.angle = float(angle)
        self.distance = float(distance)
        self.status = str(status)

        self.data_updated.emit(
            self.angle,
            self.distance,
            self.status
        )

    def get_data(self):

        return {
            "angle": self.angle,
            "distance": self.distance,
            "status": self.status
        }
