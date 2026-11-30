import math

from OpenGL.GL import *


class OrbitPathRenderer:
    def __init__(self, radius=3.2, inclination=25.0):
        self.radius = radius
        self.inclination = math.radians(inclination)
        self.segments = 240

    def draw(self):
        glPushAttrib(
            GL_ENABLE_BIT |
            GL_LINE_BIT |
            GL_CURRENT_BIT
        )

        glDisable(GL_LIGHTING)
        glDisable(GL_TEXTURE_2D)

        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

        glLineWidth(1.8)
        glColor4f(0.0, 0.75, 1.0, 0.65)

        glBegin(GL_LINE_LOOP)

        for index in range(self.segments):
            angle = (
                2.0 * math.pi * index / self.segments
            )

            x = self.radius * math.cos(angle)
            z = self.radius * math.sin(angle)

            y = z * math.sin(self.inclination)
            z = z * math.cos(self.inclination)

            glVertex3f(x, y, z)

        glEnd()
        glPopAttrib()
