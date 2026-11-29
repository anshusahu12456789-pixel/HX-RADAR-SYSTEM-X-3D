import math

from PySide6.QtCore import QTimer
from PySide6.QtOpenGLWidgets import QOpenGLWidget

from OpenGL.GL import *
from OpenGL.GLU import gluPerspective


class SatelliteRenderer(QOpenGLWidget):

    def __init__(self):
        super().__init__()

        self.orbit_angle = 0.0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)
        self.timer.start(30)

    def animate(self):
        self.orbit_angle += 1.0
        self.update()

    def initializeGL(self):
        glEnable(GL_DEPTH_TEST)
        glEnable(GL_COLOR_MATERIAL)
        glClearColor(0.005, 0.015, 0.04, 1.0)

    def resizeGL(self, width, height):
        glViewport(0, 0, width, max(1, height))

        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()

        gluPerspective(
            45,
            width / max(1, height),
            0.1,
            100.0
        )

        glMatrixMode(GL_MODELVIEW)

    def draw_satellite(self):

        # Central satellite body
        glColor3f(0.8, 0.85, 0.95)

        glBegin(GL_QUADS)

        vertices = [
            (-0.15, -0.15, 0.15),
            (0.15, -0.15, 0.15),
            (0.15, 0.15, 0.15),
            (-0.15, 0.15, 0.15)
        ]

        for vertex in vertices:
            glVertex3f(*vertex)

        glEnd()

        # Solar panels
        for side in [-1, 1]:

            glColor3f(0.0, 0.5, 0.9)

            glBegin(GL_QUADS)

            glVertex3f(side * 0.2, -0.08, 0)
            glVertex3f(side * 0.8, -0.08, 0)
            glVertex3f(side * 0.8, 0.08, 0)
            glVertex3f(side * 0.2, 0.08, 0)

            glEnd()

    def paintGL(self):

        glClear(
            GL_COLOR_BUFFER_BIT |
            GL_DEPTH_BUFFER_BIT
        )

        glLoadIdentity()
        glTranslatef(0, 0, -4)

        angle = math.radians(self.orbit_angle)

        glTranslatef(
            1.5 * math.cos(angle),
            0.0,
            1.5 * math.sin(angle)
        )

        glRotatef(self.orbit_angle, 0, 1, 0)

        self.draw_satellite()
