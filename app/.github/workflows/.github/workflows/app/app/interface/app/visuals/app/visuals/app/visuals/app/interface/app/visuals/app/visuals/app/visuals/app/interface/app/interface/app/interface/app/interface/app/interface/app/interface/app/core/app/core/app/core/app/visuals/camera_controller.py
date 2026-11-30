class CameraController:

    def __init__(self):

        self.rotation_x = 15.0
        self.rotation_y = 0.0
        self.rotation_z = 0.0

        self.zoom = 1.0

        self.minimum_zoom = 0.5
        self.maximum_zoom = 2.5

    def rotate(self, x, y, z):

        self.rotation_x += float(x)
        self.rotation_y += float(y)
        self.rotation_z += float(z)

        self.rotation_x %= 360
        self.rotation_y %= 360
        self.rotation_z %= 360

    def set_zoom(self, value):

        self.zoom = max(
            self.minimum_zoom,
            min(float(value), self.maximum_zoom)
        )

    def reset(self):

        self.rotation_x = 15.0
        self.rotation_y = 0.0
        self.rotation_z = 0.0
        self.zoom = 1.0

    def get_camera_state(self):

        return {
            "rotation_x": self.rotation_x,
            "rotation_y": self.rotation_y,
            "rotation_z": self.rotation_z,
            "zoom": self.zoom
        }
