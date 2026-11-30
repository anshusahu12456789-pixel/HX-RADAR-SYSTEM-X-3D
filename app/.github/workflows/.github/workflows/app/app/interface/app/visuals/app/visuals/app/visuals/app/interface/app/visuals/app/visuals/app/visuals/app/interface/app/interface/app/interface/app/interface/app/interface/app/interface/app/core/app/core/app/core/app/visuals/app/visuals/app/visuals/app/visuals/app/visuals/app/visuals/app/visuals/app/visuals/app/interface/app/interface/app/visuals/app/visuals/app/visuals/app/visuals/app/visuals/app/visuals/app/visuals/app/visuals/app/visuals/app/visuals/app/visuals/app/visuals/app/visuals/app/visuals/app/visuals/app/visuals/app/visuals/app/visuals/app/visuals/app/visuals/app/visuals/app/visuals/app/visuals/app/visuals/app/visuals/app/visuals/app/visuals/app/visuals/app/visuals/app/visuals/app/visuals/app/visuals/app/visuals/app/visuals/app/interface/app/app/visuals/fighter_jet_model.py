import math

from OpenGL.GL import *
from OpenGL.GLU import *


class FighterJetModel:
    def __init__(self):
        self.rotation = 0.0
        self.scale = 1.0
        self.quadric = None

    def initialize(self):
        self.quadric = gluNewQuadric()
        gluQuadricNormals(self.quadric, GLU_SMOOTH)

    def draw_fuselage(self):
        glPushMatrix()

        glColor3f(0.48, 0.55, 0.65)

        # Main aircraft body
        glPushMatrix()
        glScalef(0.38, 0.32, 2.8)
        gluSphere(self.quadric, 0.5, 32, 24)
        glPopMatrix()

        # Nose cone
        glPushMatrix()
        glTranslatef(0.0, 0.0, -1.65)
        glScalef(0.22, 0.22, 0.85)
        gluSphere(self.quadric, 0.5, 24, 18)
        glPopMatrix()

        glPopMatrix()

    def draw_wings(self):
        glColor3f(0.35, 0.43, 0.55)

        # Left and right swept wings
        for side in (-1, 1):
            glBegin(GL_TRIANGLES)

            glVertex3f(0.0, 0.0, -0.15)
            glVertex3f(side * 2.0, 0.0, 0.75)
            glVertex3f(side * 1.45, 0.0, 1.15)

            glVertex3f(0.0, 0.0, -0.15)
            glVertex3f(side * 1.45, 0.0, 1.15)
            glVertex3f(0.0, 0.0, 0.65)

            glEnd()

    def draw_tail(self):
        glColor3f(0.25, 0.34, 0.46)

        for side in (-1, 1):
            glBegin(GL_TRIANGLES)

            glVertex3f(0.0, 0.0, 1.15)
            glVertex3f(side * 0.65, 0.0, 2.1)
            glVertex3f(0.0, 0.0, 2.0)

            glEnd()

        # Vertical tail fin
        glBegin(GL_TRIANGLES)

        glVertex3f(0.0, 0.0, 1.1)
        glVertex3f(0.0, 0.85, 2.0)
        glVertex3f(0.0, 0.0, 2.0)

        glEnd()

    def draw_cockpit(self):
        glPushMatrix()

        glTranslatef(0.0, 0.25, -0.65)
        glScalef(0.22, 0.24, 0.55)

        glColor4f(0.08, 0.55, 0.85, 0.85)

        gluSphere(self.quadric, 1.0, 32, 24)

        glPopMatrix()

    def draw_engines(self):
        for side in (-1, 1):
            glPushMatrix()

            glTranslatef(side * 0.2, -0.05, 1.15)
            glScalef(0.12, 0.12, 0.35)

            glColor3f(0.12, 0.16, 0.22)

            gluCylinder(
                self.quadric,
                0.8,
                0.65,
                1.0,
                24,
                8
            )

            glPopMatrix()

    def draw(self):
        if self.quadric is None:
            return

        glPushMatrix()

        glScalef(
            self.scale,
            self.scale,
            self.scale
        )

        glRotatef(
            self.rotation,
            0.0,
            1.0,
            0.0
        )

        self.draw_fuselage()
        self.draw_wings()
        self.draw_tail()
        self.draw_cockpit()
        self.draw_engines()

        glPopMatrix()

    def update(self, delta_time):
        self.rotation = (
            self.rotation + delta_time * 3.0
        ) % 360.0

    def cleanup(self):
        if self.quadric is not None:
            gluDeleteQuadric(self.quadric)
            self.quadric = None
