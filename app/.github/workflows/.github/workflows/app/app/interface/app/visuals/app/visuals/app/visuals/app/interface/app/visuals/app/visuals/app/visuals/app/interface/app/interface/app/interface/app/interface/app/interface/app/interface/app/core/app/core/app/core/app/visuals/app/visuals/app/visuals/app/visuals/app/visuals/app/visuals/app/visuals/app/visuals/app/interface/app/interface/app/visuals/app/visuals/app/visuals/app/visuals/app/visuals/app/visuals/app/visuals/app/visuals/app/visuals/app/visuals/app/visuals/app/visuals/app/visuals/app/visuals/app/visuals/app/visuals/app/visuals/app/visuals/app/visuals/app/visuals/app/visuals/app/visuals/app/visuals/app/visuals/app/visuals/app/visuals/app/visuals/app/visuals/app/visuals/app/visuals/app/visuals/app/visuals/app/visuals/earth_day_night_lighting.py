from OpenGL.GL import *


class EarthDayNightLighting:
    def __init__(self):
        self.intensity = 1.0
        self.sun_direction = [-1.0, 0.3, 0.5, 0.0]
        self.ambient = [0.12, 0.12, 0.18, 1.0]

    def initialize(self):
        glEnable(GL_LIGHTING)
        glEnable(GL_LIGHT0)

        glLightfv(
            GL_LIGHT0,
            GL_POSITION,
            self.sun_direction
        )

        glLightfv(
            GL_LIGHT0,
            GL_AMBIENT,
            self.ambient
        )

        glLightfv(
            GL_LIGHT0,
            GL_DIFFUSE,
            [1.0, 0.95, 0.82, 1.0]
        )

        glLightfv(
            GL_LIGHT0,
            GL_SPECULAR,
            [0.8, 0.85, 1.0, 1.0]
        )

        glEnable(GL_COLOR_MATERIAL)
        glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)

    def set_intensity(self, value):
        self.intensity = max(0.0, min(1.5, float(value)))

        glLightfv(
            GL_LIGHT0,
            GL_DIFFUSE,
            [
                self.intensity,
                self.intensity * 0.95,
                self.intensity * 0.82,
                1.0
            ]
        )

    def set_sun_direction(self, x, y, z):
        self.sun_direction = [
            float(x),
            float(y),
            float(z),
            0.0
        ]

        glLightfv(
            GL_LIGHT0,
            GL_POSITION,
            self.sun_direction
        )

    def disable(self):
        glDisable(GL_LIGHT0)
        glDisable(GL_LIGHTING)
