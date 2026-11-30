from collections import deque
from PySide6.QtCore import QObject, Signal


class GraphData(QObject):

    data_updated = Signal()

    def __init__(self, max_points=100):
        super().__init__()

        self.angles = deque(maxlen=max_points)
        self.distances = deque(maxlen=max_points)
        self.detections = deque(maxlen=max_points)

    def add_reading(self, angle, distance, detected):

        self.angles.append(float(angle))
        self.distances.append(float(distance))
        self.detections.append(bool(detected))

        self.data_updated.emit()

    def get_graph_data(self):

        return {
            "angles": list(self.angles),
            "distances": list(self.distances),
            "detections": list(self.detections)
        }

    def clear(self):

        self.angles.clear()
        self.distances.clear()
        self.detections.clear()

        self.data_updated.emit()
