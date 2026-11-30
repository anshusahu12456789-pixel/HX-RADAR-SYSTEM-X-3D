from OpenGL.GL import *
from OpenGL.GLU import *


class AtmosphereGlowRenderer:
    def __init__(self, earth_radius=2.0):
        self.earth_radius = earth_radius
        self.quadric = None
        self.pulse_time = 0.0

    def initialize(self):
        self.quadric = gluNewQuadric()
        gluQuadricNormals(self.quadric, GLU_SMOOTH)

    def update(self, delta_time):
        self.pulse_time += delta_time

    def draw(self):
        if self.quadric is None:
            return

        pulse = 0.08 * (
            0.5 + 0.5 * __import__("math").sin(self.pulse_time * 1.2)
        )

        glPushAttrib(GL_ENABLE_BIT | GL_COLOR_BUFFER_BIT)

        glDisable(GL_LIGHTING)
        glDisable(GL_TEXTURE_2D)
        glEnable(GL_BLEND)

        glBlendFunc(GL_SRC_ALPHA, GL_ONE)

        # Inner atmospheric layer
        glColor4f(0.12, 0.55, 1.0, 0.22 + pulse)

        gluSphere(
            self.quadric,
            self.earth_radius * 1.035,
            64,
            48
        )

        # Outer atmospheric layer
        glColor4f(0.05, 0.35, 1.0, 0.09 + pulse * 0.4)

        gluSphere(
            self.quadric,
            self.earth_radius * 1.075,
            64,
            48
        )

        glDisable(GL_BLEND)
        glPopAttrib()

    def cleanup(self):
        if self.quadric is not None:
            gluDeleteQuadric(self.quadric)
            self.quadric = None
