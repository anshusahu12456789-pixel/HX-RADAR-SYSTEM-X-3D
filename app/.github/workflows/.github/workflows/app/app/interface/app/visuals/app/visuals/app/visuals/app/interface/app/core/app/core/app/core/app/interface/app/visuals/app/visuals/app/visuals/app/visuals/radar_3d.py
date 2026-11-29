import math

from PySide6.QtCore import QTimer
from PySide6.QtOpenGLWidgets import QOpenGLWidget

from OpenGL.GL import *


class Radar3D(QOpenGLWidget):

    def __init__(self):
        super().__init__()

        self.angle = 0.0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)
        self.timer.start(30)

    def animate(self):
        self.angle = (self.angle + 2.0) % 360
        self.update()

    def initializeGL(self):
        glClearColor(0.0, 0.025, 0.012, 1.0)

    def resizeGL(self, width, height):
        glViewport(0, 0, width, height)

        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()

        glOrtho(-1.2, 1.2, -1.2, 1.2, -1, 1)

        glMatrixMode(GL_MODELVIEW)

    def draw_rings(self):

        glColor3f(0.0, 0.8, 0.3)
        glLineWidth(1.5)

        for radius in [0.25, 0.5, 0.75, 1.0]:

            glBegin(GL_LINE_LOOP)

            for i in range(120):

                angle = 2 * math.pi * i / 120

                glVertex2f(
                    radius * math.cos(angle),
                    radius * math.sin(angle)
                )

            glEnd()

    def draw_sweep(self):

        angle = math.radians(self.angle)

        glBegin(GL_TRIANGLES)

        glColor4f(0.0, 1.0, 0.35, 0.8)
        glVertex2f(0, 0)

        glColor4f(0.0, 0.4, 0.15, 0.05)

        glVertex2f(
            math.cos(angle - 0.25),
            math.sin(angle - 0.25)
        )

        glVertex2f(
            math.cos(angle + 0.25),
            math.sin(angle + 0.25)
        )

        glEnd()

    def paintGL(self):

        glClear(
            GL_COLOR_BUFFER_BIT |
            GL_DEPTH_BUFFER_BIT
        )

        glLoadIdentity()

        self.draw_rings()
        self.draw_sweep()
