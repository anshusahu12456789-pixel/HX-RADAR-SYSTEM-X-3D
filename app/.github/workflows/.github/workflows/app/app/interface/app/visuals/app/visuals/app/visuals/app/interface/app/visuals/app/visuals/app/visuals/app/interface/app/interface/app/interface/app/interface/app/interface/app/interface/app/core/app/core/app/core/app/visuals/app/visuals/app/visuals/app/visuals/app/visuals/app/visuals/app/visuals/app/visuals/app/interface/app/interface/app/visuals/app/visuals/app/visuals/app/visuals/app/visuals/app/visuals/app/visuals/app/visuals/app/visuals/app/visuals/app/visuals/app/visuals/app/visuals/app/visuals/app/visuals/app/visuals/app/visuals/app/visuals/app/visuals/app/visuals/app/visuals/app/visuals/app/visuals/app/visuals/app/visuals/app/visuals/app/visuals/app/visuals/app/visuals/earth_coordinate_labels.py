class EarthCoordinateLabels:
    def __init__(self):
        self.labels = [
            {"latitude": 0, "text": "EQUATOR"},
            {"latitude": 30, "text": "30 N"},
            {"latitude": 60, "text": "60 N"},
            {"latitude": -30, "text": "30 S"},
            {"latitude": -60, "text": "60 S"},
        ]

        self.visible = True

    def get_labels(self):
        if not self.visible:
            return []

        return self.labels

    def set_visible(self, value):
        self.visible = bool(value)

    def get_label_count(self):
        return len(self.get_labels())
