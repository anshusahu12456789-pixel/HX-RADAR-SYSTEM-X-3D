class ModelTransform:

    def __init__(self):

        self.position = [0.0, 0.0, 0.0]
        self.rotation = [0.0, 0.0, 0.0]
        self.scale = [1.0, 1.0, 1.0]

    def set_position(self, x, y, z):

        self.position = [
            float(x),
            float(y),
            float(z)
        ]

    def set_rotation(self, x, y, z):

        self.rotation = [
            float(x) % 360,
            float(y) % 360,
            float(z) % 360
        ]

    def set_scale(self, x, y=None, z=None):

        if y is None:
            y = x

        if z is None:
            z = x

        self.scale = [
            max(0.01, float(x)),
            max(0.01, float(y)),
            max(0.01, float(z))
        ]

    def get_transform(self):

        return {
            "position": tuple(self.position),
            "rotation": tuple(self.rotation),
            "scale": tuple(self.scale)
        }

    def reset(self):

        self.position = [0.0, 0.0, 0.0]
        self.rotation = [0.0, 0.0, 0.0]
        self.scale = [1.0, 1.0, 1.0]
