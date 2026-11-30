from OpenGL.GL import *
from math import sin, cos, pi


class SatelliteAntenna:
    def __init__(self):
        self.dish_color = (0.78, 0.82, 0.9)
        self.support_color = (0.95, 0.72, 0.32)

    def draw_dish(self):
        segments = 32
        rings = 12

        glColor3f(*self.dish_color)

        for ring in range(rings):
            r1 = ring / rings
            r2 = (ring + 1) / rings

            glBegin(GL_QUAD_STRIP)

            for i in range(segments + 1):
                angle = 2 * pi * i / segments

                for radius in (r1, r2):
                    x = radius * cos(angle)
                    y = radius * sin(angle)
                    z = 0.28 * radius * radius

                    glVertex3f(x, y, z)

            glEnd()

    def draw(self):
        glPushMatrix()

        glTranslatef(0.42, 0.48, 0.15)
        glRotatef(-35, 1, 0, 0)

        # Dish support
        glColor3f(*self.support_color)

        glBegin(GL_LINES)
        glVertex3f(0, 0, -0.15)
        glVertex3f(0, 0, 0.25)
        glEnd()

        # Reflector dish
        self.draw_dish()

        # Central feed antenna
        glPointSize(5)
        glColor3f(0.2, 0.85, 1.0)

        glBegin(GL_POINTS)
        glVertex3f(0, 0, 0.34)
        glEnd()

        glPopMatrix()
