from OpenGL.GL import *


class SatelliteFrame:
    def __init__(self):
        self.metal_color = (0.72, 0.78, 0.88)
        self.gold_color = (0.95, 0.72, 0.32)

    def draw_beam(self, start, end, color):
        glColor3f(*color)

        glBegin(GL_LINES)
        glVertex3f(*start)
        glVertex3f(*end)
        glEnd()

    def draw(self):
        glPushMatrix()

        # Main horizontal support
        self.draw_beam(
            (-1.15, 0, 0),
            (1.15, 0, 0),
            self.metal_color
        )

        # Left and right panel supports
        for side in (-1, 1):
            x = side * 1.15

            self.draw_beam(
                (x, -0.65, 0),
                (x, 0.65, 0),
                self.metal_color
            )

            self.draw_beam(
                (x - side * 0.9, -0.65, 0),
                (x + side * 0.9, -0.65, 0),
                self.gold_color
            )

            self.draw_beam(
                (x - side * 0.9, 0.65, 0),
                (x + side * 0.9, 0.65, 0),
                self.gold_color
            )

        # Central antenna support
        self.draw_beam(
            (0, 0.3, 0),
            (0, 0.95, 0),
            self.gold_color
        )

        glPopMatrix()
