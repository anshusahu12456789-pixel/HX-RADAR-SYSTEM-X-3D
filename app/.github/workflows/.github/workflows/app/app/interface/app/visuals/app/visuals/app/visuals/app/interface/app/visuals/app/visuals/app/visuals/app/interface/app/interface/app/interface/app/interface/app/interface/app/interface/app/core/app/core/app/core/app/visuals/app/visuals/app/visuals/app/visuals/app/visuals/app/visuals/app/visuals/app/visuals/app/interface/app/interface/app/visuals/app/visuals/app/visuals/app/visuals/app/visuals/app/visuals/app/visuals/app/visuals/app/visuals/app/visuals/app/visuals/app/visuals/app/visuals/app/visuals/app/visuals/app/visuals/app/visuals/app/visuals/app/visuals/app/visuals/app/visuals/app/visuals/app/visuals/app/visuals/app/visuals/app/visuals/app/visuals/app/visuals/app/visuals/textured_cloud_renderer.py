from OpenGL.GL import *
from OpenGL.GLU import *


class TexturedCloudRenderer:
    def __init__(self, texture_id, radius=2.04):
        self.texture_id = texture_id
        self.radius = radius
        self.quadric = None
        self.rotation = 0.0

    def initialize(self):
        self.quadric = gluNewQuadric()

        gluQuadricTexture(self.quadric, GL_TRUE)
        gluQuadricNormals(self.quadric, GLU_SMOOTH)

    def update(self, delta_time):
        self.rotation = (
            self.rotation + delta_time * 2.0
        ) % 360.0

    def draw(self):
        if self.quadric is None or self.texture_id is None:
            return

        glPushAttrib(GL_ENABLE_BIT | GL_COLOR_BUFFER_BIT)

        glEnable(GL_TEXTURE_2D)
        glEnable(GL_BLEND)

        glBlendFunc(
            GL_SRC_ALPHA,
            GL_ONE_MINUS_SRC_ALPHA
        )

        glDisable(GL_LIGHTING)
        glColor4f(1.0, 1.0, 1.0, 0.75)

        glBindTexture(GL_TEXTURE_2D, self.texture_id)

        glPushMatrix()
        glRotatef(self.rotation, 0.0, 1.0, 0.0)

        gluSphere(
            self.quadric,
            self.radius,
            96,
            64
        )

        glPopMatrix()

        glDisable(GL_TEXTURE_2D)
        glPopAttrib()

    def cleanup(self):
        if self.quadric is not None:
            gluDeleteQuadric(self.quadric)
            self.quadric = None
