import math

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QOpenGLWidget

from OpenGL.GL import *
from OpenGL.GLU import *

from app.visuals.orbit_physics import OrbitPhysics


class OrbitalScene(QOpenGLWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.orbit = OrbitPhysics()
        self.last_time = 0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_scene)
        self.timer.start(16)

    def initializeGL(self):

        glEnable(GL_DEPTH_TEST)
        glEnable(GL_LIGHTING)
        glEnable(GL_LIGHT0)
        glEnable(GL_COLOR_MATERIAL)

        glClearColor(0.005, 0.015, 0.04, 1.0)

        light_position = [4.0, 3.0, 5.0, 1.0]

        glLightfv(
            GL_LIGHT0,
            GL_POSITION,
            light_position
        )

    def resizeGL(self, width, height):

        height = max(1, height)

        glViewport(0, 0, width, height)

        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()

        gluPerspective(
            45.0,
            width / height,
            0.1,
            100.0
        )

        glMatrixMode(GL_MODELVIEW)

    def update_scene(self):

        now = self.timer.remainingTime()

        delta_time = 0.016

        self.orbit.update(delta_time)

        self.update()

    def paintGL(self):

        glClear(
            GL_COLOR_BUFFER_BIT |
            GL_DEPTH_BUFFER_BIT
        )

        glLoadIdentity()

        glTranslatef(0.0, 0.0, -7.0)

        self.draw_earth()
        self.draw_satellite()

    def draw_earth(self):

        glPushMatrix()

        glRotatef(
            self.orbit.earth_rotation,
            0.0, 1.0, 0.0
        )

        glColor3f(0.05, 0.25, 0.75)

        sphere = gluNewQuadric()

        gluSphere(
            sphere,
            1.0,
            48,
            48
        )

        gluDeleteQuadric(sphere)

        glPopMatrix()

    def draw_satellite(self):

        x, y, z = self.orbit.get_satellite_position()

        glPushMatrix()

        glTranslatef(x, y, z)

        glColor3f(0.8, 0.85, 0.9)

        glPushMatrix()
        glScalef(0.18, 0.12, 0.22)

        glBegin(GL_QUADS)

        glVertex3f(-1, -1, 1)
        glVertex3f(1, -1, 1)
        glVertex3f(1, 1, 1)
        glVertex3f(-1, 1, 1)

        glEnd()
        glPopMatrix()

        self.draw_solar_panel(-1)
        self.draw_solar_panel(1)

        glPopMatrix()

    def draw_solar_panel(self, side):

        glPushMatrix()

        glTranslatef(side * 0.28, 0.0, 0.0)
        glScalef(0.22, 0.025, 0.35)

        glColor3f(0.05, 0.35, 0.85)

        glBegin(GL_QUADS)

        glVertex3f(-1, -1, 0)
        glVertex3f(1, -1, 0)
        glVertex3f(1, 1, 0)
        glVertex3f(-1, 1, 0)

        glEnd()

        glPopMatrix()
