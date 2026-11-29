from PySide6.QtCore import QObject, QTimer, Signal


class OrbitalEnvironment(QObject):

    animation_updated = Signal(float)

    def __init__(self):
        super().__init__()

        self.rotation = 0.0
        self.orbit_angle = 0.0
        self.aircraft_angle = 0.0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_animation)
        self.timer.start(30)

    def update_animation(self):

        self.rotation = (
            self.rotation + 0.3
        ) % 360

        self.orbit_angle = (
            self.orbit_angle + 1.0
        ) % 360

        self.aircraft_angle = (
            self.aircraft_angle + 0.5
        ) % 360

        self.animation_updated.emit(
            self.rotation
        )

    def get_animation_state(self):

        return {
            "earth_rotation": self.rotation,
            "satellite_orbit": self.orbit_angle,
            "aircraft_rotation": self.aircraft_angle
        }
