from collections import deque


class GraphController:

    def __init__(self, max_points=100):

        self.max_points = max_points

        self.distance_data = deque(maxlen=max_points)
        self.angle_data = deque(maxlen=max_points)
        self.detection_data = deque(maxlen=max_points)

        self.graph_visible = True
        self.animation_enabled = True

    def add_reading(self, angle, distance, detected):

        self.angle_data.append(float(angle))
        self.distance_data.append(float(distance))
        self.detection_data.append(bool(detected))

    def get_graph_data(self):

        return {
            "angle": list(self.angle_data),
            "distance": list(self.distance_data),
            "detection": list(self.detection_data)
        }

    def clear_data(self):

        self.angle_data.clear()
        self.distance_data.clear()
        self.detection_data.clear()

    def set_visible(self, visible):

        self.graph_visible = bool(visible)

    def set_animation(self, enabled):

        self.animation_enabled = bool(enabled)
