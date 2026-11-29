import math

from PySide6.QtCore import QTimer
from PySide6.QtOpenGLWidgets import QOpenGLWidget

from OpenGL.GL import *
from OpenGL.GLU import gluPerspective


class AircraftRenderer(QOpenGLWidget):

    def __init__(self):
        super().__init__()

        self.rotation = 0.0
        self.pitch = 0.0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)
        self.timer.start(30)

    def animate(self):
        self.rotation += 0.5
        self.pitch = 8 * math.sin(
            math.radians(self.rotation * 2)
        )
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
            (3.0, 4.0, 5.0, 1.0)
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

    def draw_aircraft(self):

        glColor3f(0.65, 0.72, 0.82)

        # Main aircraft fuselage
        glBegin(GL_TRIANGLES)

        vertices = [
            (0, 0, 1.5),
            (-0.16, -0.12, -1.0),
            (0.16, -0.12, -1.0),

            (0, 0, 1.5),
            (0.16, 0.12, -1.0),
            (-0.16, 0.12, -1.0),

            # Left wing
            (0, 0, 0.5),
            (-1.5, 0, -0.6),
            (-0.12, 0, -0.8),

            # Right wing
            (0, 0, 0.5),
            (0.12, 0, -0.8),
            (1.5, 0, -0.6),

            # Tail wings
            (0, 0, -0.65),
            (-0.65, 0, -1.25),
            (-0.1, 0, -1.1),

            (0, 0, -0.65),
            (0.1, 0, -1.1),
            (0.65, 0, -1.25)
        ]

        for vertex in vertices:
            glVertex3f(*vertex)

        glEnd()

    def paintGL(self):

        glClear(
            GL_COLOR_BUFFER_BIT |
            GL_DEPTH_BUFFER_BIT
        )

        glLoadIdentity()
        glTranslatef(0, 0, -5)

        glRotatef(self.pitch, 1, 0, 0)
        glRotatef(self.rotation, 0, 1, 0)

        self.draw_aircraft()
