import time
import math

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QOpenGLWidget

from OpenGL.GL import *
from OpenGL.GLU import *

from app.visuals.fighter_jet_model import FighterJetModel
from app.visuals.fighter_jet_animation import FighterJetAnimation


class FighterJetWidget(QOpenGLWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.jet = FighterJetModel()
        self.animation = FighterJetAnimation()

        self.last_time = time.perf_counter()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update)
        self.timer.start(16)

    def initializeGL(self):
        glEnable(GL_DEPTH_TEST)
        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

        glClearColor(0.015, 0.025, 0.06, 1.0)

        glEnable(GL_LIGHTING)
        glEnable(GL_LIGHT0)
        glEnable(GL_COLOR_MATERIAL)

        glLightfv(
            GL_LIGHT0,
            GL_POSITION,
            (4.0, 5.0, 8.0, 1.0)
        )

        glLightfv(
            GL_LIGHT0,
            GL_DIFFUSE,
            (0.9, 0.95, 1.0, 1.0)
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

    def paintGL(self):
        current_time = time.perf_counter()

        delta_time = min(
            current_time - self.last_time,
            0.05
        )

        self.last_time = current_time

        self.animation.update(delta_time)

        glClear(
            GL_COLOR_BUFFER_BIT |
            GL_DEPTH_BUFFER_BIT
        )

        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()

        gluLookAt(
            0.0, 2.0, 8.0,
            0.0, 0.0, 0.0,
            0.0, 1.0, 0.0
        )

        glPushMatrix()

        glTranslatef(
            self.animation.x,
            self.animation.y,
            self.animation.z
        )

        glRotatef(
            self.animation.heading,
            0.0, 1.0, 0.0
        )

        glRotatef(
            self.animation.pitch,
            1.0, 0.0, 0.0
        )

        glRotatef(
            self.animation.roll,
            0.0, 0.0, 1.0
        )

        self.jet.draw()

        glPopMatrix()

    def pause_animation(self):
        self.animation.pause()

    def resume_animation(self):
        self.animation.resume()

    def reset_animation(self):
        self.animation.reset()
        self.update()
