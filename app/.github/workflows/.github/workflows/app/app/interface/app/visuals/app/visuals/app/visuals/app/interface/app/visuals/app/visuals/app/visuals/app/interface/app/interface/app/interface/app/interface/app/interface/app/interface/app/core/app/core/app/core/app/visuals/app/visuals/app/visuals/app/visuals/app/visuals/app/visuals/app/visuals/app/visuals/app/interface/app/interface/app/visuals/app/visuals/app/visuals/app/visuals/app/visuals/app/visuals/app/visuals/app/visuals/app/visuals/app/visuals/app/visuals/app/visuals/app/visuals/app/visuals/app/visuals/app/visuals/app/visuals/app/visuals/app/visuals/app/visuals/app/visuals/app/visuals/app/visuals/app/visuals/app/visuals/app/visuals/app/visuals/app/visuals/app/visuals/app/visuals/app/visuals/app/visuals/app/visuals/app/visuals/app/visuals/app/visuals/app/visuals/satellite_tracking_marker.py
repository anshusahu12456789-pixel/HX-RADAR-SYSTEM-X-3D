import math

from OpenGL.GL import *


class SatelliteTrackingMarker:
    def __init__(self):
        self.position = (0.0, 0.0, 0.0)
        self.pulse_time = 0.0
        self.marker_size = 0.09

    def update(self, delta_time, position):
        self.pulse_time += delta_time

        self.position = (
            float(position[0]),
            float(position[1]),
            float(position[2])
        )

    def draw(self):
        x, y, z = self.position

        pulse = (
            math.sin(self.pulse_time * 4.0) + 1.0
        ) * 0.5

        size = self.marker_size + pulse * 0.035

        glPushAttrib(
            GL_ENABLE_BIT |
            GL_POINT_BIT |
            GL_CURRENT_BIT
        )

        glDisable(GL_LIGHTING)
        glDisable(GL_TEXTURE_2D)

        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE)

        glPointSize(12.0 + pulse * 8.0)
        glColor4f(0.0, 0.9, 1.0, 0.9)

        glBegin(GL_POINTS)
        glVertex3f(x, y, z)
        glEnd()

        glPopAttrib()

    def get_position(self):
        return self.position
