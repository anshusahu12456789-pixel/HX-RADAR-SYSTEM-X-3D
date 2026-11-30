from OpenGL.GL import *


class EarthLighting:
    def __init__(self):
        self.ambient = (0.12, 0.12, 0.18, 1.0)
        self.diffuse = (0.95, 0.95, 1.0, 1.0)
        self.position = (-5.0, 3.0, 6.0, 1.0)

    def enable(self):
        glEnable(GL_LIGHTING)
        glEnable(GL_LIGHT0)
        glEnable(GL_COLOR_MATERIAL)

        glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)

        glLightfv(GL_LIGHT0, GL_AMBIENT, self.ambient)
        glLightfv(GL_LIGHT0, GL_DIFFUSE, self.diffuse)
        glLightfv(GL_LIGHT0, GL_POSITION, self.position)

        glEnable(GL_NORMALIZE)

    def disable(self):
        glDisable(GL_LIGHT0)
        glDisable(GL_LIGHTING)

    def set_light_position(self, x, y, z):
        self.position = (float(x), float(y), float(z), 1.0)

    def set_intensity(self, intensity):
        value = max(0.0, min(float(intensity), 1.0))

        self.diffuse = (
            value,
            value,
            min(1.0, value + 0.05),
            1.0
        )
