from PySide6.QtCore import QObject, QTimer, Signal


class ScanController(QObject):

    angle_changed = Signal(float)
    scanning_changed = Signal(bool)

    def __init__(self):
        super().__init__()

        self.angle = 0.0
        self.speed = 2.0
        self.scanning = False

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_scan)

    def start(self):

        if not self.scanning:
            self.scanning = True
            self.timer.start(30)
            self.scanning_changed.emit(True)

    def stop(self):

        self.timer.stop()
        self.scanning = False
        self.scanning_changed.emit(False)

    def update_scan(self):

        self.angle = (self.angle + self.speed) % 360
        self.angle_changed.emit(self.angle)

    def set_speed(self, speed):

        self.speed = max(0.1, min(float(speed), 10.0))
