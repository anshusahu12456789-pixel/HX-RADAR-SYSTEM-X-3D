import math
import random

from OpenGL.GL import *


class StarfieldRenderer:
    def __init__(self, star_count=900, radius=45.0):
        self.star_count = star_count
        self.radius = radius
        self.stars = []
        self.rotation = 0.0

    def initialize(self):
        random.seed(42)
        self.stars.clear()

        for _ in range(self.star_count):
            theta = random.uniform(0.0, 2.0 * math.pi)
            z = random.uniform(-1.0, 1.0)

            ring = math.sqrt(1.0 - z * z)

            x = ring * math.cos(theta)
            y = ring * math.sin(theta)

            brightness = random.uniform(0.45, 1.0)
            size = random.uniform(1.0, 2.5)

            self.stars.append(
                (x, y, z, brightness, size)
            )

    def update(self, delta_time):
        self.rotation = (
            self.rotation + delta_time * 0.15
        ) % 360.0

    def draw(self):
        if not self.stars:
            return

        glPushAttrib(GL_ENABLE_BIT | GL_POINT_BIT | GL_CURRENT_BIT)

        glDisable(GL_LIGHTING)
        glDisable(GL_TEXTURE_2D)
        glDisable(GL_DEPTH_TEST)

        glPointSize(1.5)
        glBegin(GL_POINTS)

        for x, y, z, brightness, size in self.stars:
            glColor3f(
                brightness,
                brightness,
                min(1.0, brightness + 0.08)
            )

            glVertex3f(
                x * self.radius,
                y * self.radius,
                z * self.radius
            )

        glEnd()

        glEnable(GL_DEPTH_TEST)
        glPopAttrib()

    def cleanup(self):
        self.stars.clear()
