from OpenGL.GL import *
from OpenGL.GLU import *


class EarthCloudLayer:
    def __init__(self):
        self.rotation = 0.0
        self.rotation_speed = 2.0
        self.radius = 2.025
        self.quadric = gluNewQuadric()

    def update(self, delta_time):
        self.rotation = (
            self.rotation + self.rotation_speed * delta_time
        ) % 360.0

    def draw(self):
        glPushAttrib(GL_ALL_ATTRIB_BITS)
        glPushMatrix()

        glRotatef(self.rotation, 0, 1, 0)

        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
        glDepthMask(GL_FALSE)

        glColor4f(0.85, 0.92, 1.0, 0.13)

        gluSphere(
            self.quadric,
            self.radius,
            48,
            48
        )

        glDepthMask(GL_TRUE)

        glPopMatrix()
        glPopAttrib()

    def set_speed(self, speed):
        self.rotation_speed = float(speed)
