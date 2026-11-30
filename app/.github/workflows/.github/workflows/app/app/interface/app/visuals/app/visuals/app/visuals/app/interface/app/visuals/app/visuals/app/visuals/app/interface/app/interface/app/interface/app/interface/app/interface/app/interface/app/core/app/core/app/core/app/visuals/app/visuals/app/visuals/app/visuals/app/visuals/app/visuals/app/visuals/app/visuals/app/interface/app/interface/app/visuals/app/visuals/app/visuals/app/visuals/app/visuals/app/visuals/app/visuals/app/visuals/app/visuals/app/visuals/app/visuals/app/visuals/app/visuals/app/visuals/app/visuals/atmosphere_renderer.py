from OpenGL.GL import *
from OpenGL.GLU import *


class AtmosphereRenderer:
    def __init__(self):
        self.radius = 2.08
        self.color = (0.12, 0.55, 1.0)

        self.quadric = gluNewQuadric()

    def draw(self):
        glPushAttrib(GL_ALL_ATTRIB_BITS)

        glPushMatrix()

        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE)
        glDepthMask(GL_FALSE)

        glColor4f(
            self.color[0],
            self.color[1],
            self.color[2],
            0.16
        )

        gluSphere(
            self.quadric,
            self.radius,
            48,
            48
        )

        glDepthMask(GL_TRUE)

        glPopMatrix()
        glPopAttrib()

    def set_color(self, color):
        self.color = tuple(color)

    def set_radius(self, radius):
        self.radius = max(1.0, float(radius))
