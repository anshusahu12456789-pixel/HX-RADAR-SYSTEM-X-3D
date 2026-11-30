import math

from OpenGL.GL import *


class EarthCoordinateGrid:
    def __init__(self, radius=2.012):
        self.radius = radius
        self.segments = 180
        self.latitude_lines = range(-60, 61, 30)
        self.longitude_lines = range(0, 360, 30)

    def draw(self):
        glPushAttrib(
            GL_ENABLE_BIT |
            GL_LINE_BIT |
            GL_CURRENT_BIT
        )

        glDisable(GL_LIGHTING)
        glDisable(GL_TEXTURE_2D)

        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

        glLineWidth(0.8)
        glColor4f(0.1, 0.8, 1.0, 0.28)

        # Latitude circles
        for latitude in self.latitude_lines:
            lat = math.radians(latitude)

            ring_radius = self.radius * math.cos(lat)
            y = self.radius * math.sin(lat)

            glBegin(GL_LINE_LOOP)

            for index in range(self.segments):
                angle = (
                    2.0 * math.pi * index / self.segments
                )

                x = ring_radius * math.cos(angle)
                z = ring_radius * math.sin(angle)

                glVertex3f(x, y, z)

            glEnd()

        # Longitude curves
        for longitude in self.longitude_lines:
            lon = math.radians(longitude)

            glBegin(GL_LINE_STRIP)

            for index in range(self.segments + 1):
                latitude = (
                    -math.pi / 2
                    + math.pi * index / self.segments
                )

                x = self.radius * math.cos(latitude) * math.cos(lon)
                y = self.radius * math.sin(latitude)
                z = self.radius * math.cos(latitude) * math.sin(lon)

                glVertex3f(x, y, z)

            glEnd()

        glPopAttrib()
