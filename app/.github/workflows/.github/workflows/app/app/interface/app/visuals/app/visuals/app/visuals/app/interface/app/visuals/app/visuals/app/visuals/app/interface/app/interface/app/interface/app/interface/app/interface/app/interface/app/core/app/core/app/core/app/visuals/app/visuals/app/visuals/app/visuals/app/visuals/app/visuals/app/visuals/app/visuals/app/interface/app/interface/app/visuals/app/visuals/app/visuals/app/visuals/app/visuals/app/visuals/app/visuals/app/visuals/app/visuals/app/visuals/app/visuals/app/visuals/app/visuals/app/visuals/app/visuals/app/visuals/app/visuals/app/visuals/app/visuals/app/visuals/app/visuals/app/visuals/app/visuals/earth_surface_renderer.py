from OpenGL.GL import *
from OpenGL.GLU import *


class EarthSurfaceRenderer:
    def __init__(self):
        self.rotation = 0.0
        self.rotation_speed = 3.0
        self.radius = 2.0
        self.quadric = gluNewQuadric()
        self.texture_id = None

        gluQuadricTexture(self.quadric, GL_TRUE)
        gluQuadricNormals(self.quadric, GLU_SMOOTH)

    def update(self, delta_time):
        self.rotation = (
            self.rotation + self.rotation_speed * delta_time
        ) % 360.0

    def set_texture(self, texture_id):
        self.texture_id = texture_id

    def draw(self):
        glPushAttrib(GL_ALL_ATTRIB_BITS)
        glPushMatrix()

        glRotatef(self.rotation, 0, 1, 0)

        if self.texture_id is not None:
            glEnable(GL_TEXTURE_2D)
            glBindTexture(GL_TEXTURE_2D, self.texture_id)
            glColor3f(1.0, 1.0, 1.0)
        else:
            glDisable(GL_TEXTURE_2D)
            glColor3f(0.08, 0.28, 0.72)

        gluSphere(
            self.quadric,
            self.radius,
            96,
            96
        )

        glBindTexture(GL_TEXTURE_2D, 0)
        glDisable(GL_TEXTURE_2D)

        glPopMatrix()
        glPopAttrib()

    def set_rotation_speed(self, speed):
        self.rotation_speed = float(speed)
