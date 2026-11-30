import time

from PySide6.QtCore import QTimer
from PySide6.QtOpenGLWidgets import QOpenGLWidget

from OpenGL.GL import *
from OpenGL.GLU import *

from app.visuals.earth_satellite_renderer import EarthSatelliteRenderer
from app.visuals.starfield_renderer import StarfieldRenderer
from app.visuals.orbit_path_renderer import OrbitPathRenderer
from app.visuals.earth_coordinate_grid import EarthCoordinateGrid


class EarthDashboardWidget(QOpenGLWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.earth_scene = EarthSatelliteRenderer()
        self.starfield = StarfieldRenderer()
        self.orbit = OrbitPathRenderer()
        self.grid = EarthCoordinateGrid()

        self.last_frame = time.perf_counter()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update)
        self.timer.start(16)

    def initializeGL(self):
        glEnable(GL_DEPTH_TEST)
        glEnable(GL_BLEND)

        glClearColor(0.005, 0.008, 0.025, 1.0)

        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        gluPerspective(45.0, 1.0, 0.1, 100.0)

        glMatrixMode(GL_MODELVIEW)

        self.starfield.initialize()
        self.earth_scene.initialize()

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
        now = time.perf_counter()
        delta_time = min(now - self.last_frame, 0.05)
        self.last_frame = now

        self.starfield.update(delta_time)
        self.earth_scene.update(delta_time)

        glClear(
            GL_COLOR_BUFFER_BIT |
            GL_DEPTH_BUFFER_BIT
        )

        glLoadIdentity()

        gluLookAt(
            0.0, 1.0, 9.0,
            0.0, 0.0, 0.0,
            0.0, 1.0, 0.0
        )

        self.starfield.draw()

        glPushMatrix()

        self.orbit.draw()
        self.earth_scene.draw()
        self.grid.draw()

        glPopMatrix()

    def cleanup(self):
        self.makeCurrent()
        self.earth_scene.cleanup()
        self.starfield.cleanup()
        self.doneCurrent()
