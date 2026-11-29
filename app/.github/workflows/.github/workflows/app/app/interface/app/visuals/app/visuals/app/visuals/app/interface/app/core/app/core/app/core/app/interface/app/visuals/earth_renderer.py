import math

from PySide6.QtCore import QTimer
from PySide6.QtOpenGLWidgets import QOpenGLWidget

from OpenGL.GL import *
from OpenGL.GLU import gluPerspective


class EarthRenderer(QOpenGLWidget):

    def __init__(self):
        super().__init__()

        self.rotation = 0.0
        self.orbit_angle = 0.0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)
        self.timer.start(30)

    def animate(self):
        self.rotation += 0.4
        self.orbit_angle += 1.2
        self.update()

    def initializeGL(self):
        glEnable(GL_DEPTH_TEST)
        glEnable(GL_LIGHTING)
        glEnable(GL_LIGHT0)
        glEnable(GL_COLOR_MATERIAL)

        glClearColor(0.005, 0.015, 0.04, 1.0)

        glLightfv(
            GL_LIGHT0,
            GL_POSITION,
            (4.0, 4.0, 5.0, 1.0)
        )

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

    def draw_sphere(self, radius):
        slices = 48
        stacks = 32

        for i in range(stacks):
            lat1 = math.pi * (-0.5 + i / stacks)
            lat2 = math.pi * (-0.5 + (i + 1) / stacks)

            glBegin(GL_QUAD_STRIP)

            for j in range(slices + 1):
                lon = 2 * math.pi * j / slices

                for lat in (lat1, lat2):
                    x = math.cos(lat) * math.cos(lon)
                    y = math.sin(lat)
                    z = math.cos(lat) * math.sin(lon)

                    glNormal3f(x, y, z)
                    glVertex3f(
                        radius * x,
                        radius * y,
                        radius * z
                    )

            glEnd()

    def draw_satellite(self):
        glPushMatrix()

        angle = math.radians(self.orbit_angle)

        glTranslatef(
            2.0 * math.cos(angle),
            0.0,
            2.0 * math.sin(angle)
        )

        glRotatef(self.orbit_angle, 0, 1, 0)

        glColor3f(0.8, 0.9, 1.0)

        glBegin(GL_QUADS)

        for face in [
            (-0.12, -0.12, 0.12),
            (0.12, -0.12, 0.12),
            (0.12, 0.12, 0.12),
            (-0.12, 0.12, 0.12)
        ]:
            glVertex3f(*face)

        glEnd()

        glPopMatrix()

    def paintGL(self):
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        glLoadIdentity()
        glTranslatef(0.0, 0.0, -6.0)

        glRotatef(20, 1, 0, 0)
        glRotatef(self.rotation, 0, 1, 0)

        glColor3f(0.05, 0.35, 0.85)
        self.draw_sphere(1.2)

        self.draw_satellite()
