import math


class EarthLabelPositioner:
    def __init__(self, radius=2.03):
        self.radius = radius

    def calculate_position(self, latitude, longitude):
        lat = math.radians(latitude)
        lon = math.radians(longitude)

        x = (
            self.radius
            * math.cos(lat)
            * math.cos(lon)
        )

        y = self.radius * math.sin(lat)

        z = (
            self.radius
            * math.cos(lat)
            * math.sin(lon)
        )

        return x, y, z

    def calculate_label_positions(self, labels):
        positions = []

        for label in labels:
            latitude = label["latitude"]

            positions.append({
                "text": label["text"],
                "position": self.calculate_position(
                    latitude,
                    0
                )
            })

        return positions
