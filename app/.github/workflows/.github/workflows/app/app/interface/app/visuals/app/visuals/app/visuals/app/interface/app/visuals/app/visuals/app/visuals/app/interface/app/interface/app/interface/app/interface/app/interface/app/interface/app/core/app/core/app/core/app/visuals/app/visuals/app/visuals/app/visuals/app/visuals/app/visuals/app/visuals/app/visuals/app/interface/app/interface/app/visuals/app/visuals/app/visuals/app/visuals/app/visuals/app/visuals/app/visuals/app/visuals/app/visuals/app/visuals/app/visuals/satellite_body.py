from OpenGL.GL import *


class SatelliteBody:
    def __init__(self):
        self.main_color = (0.68, 0.72, 0.8)
        self.gold_color = (0.95, 0.68, 0.28)
        self.sensor_color = (0.08, 0.65, 0.95)

    def draw_box(self, x, y, z, sx, sy, sz, color):
        glColor3f(*color)

        glBegin(GL_QUADS)

        faces = [
            ((0, 0, 1), [(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]),
            ((0, 0,-1), [(-1,-1,-1),(-1,1,-1),(1,1,-1),(1,-1,-1)]),
            ((1, 0, 0), [(1,-1,-1),(1,1,-1),(1,1,1),(1,-1,1)]),
            ((-1,0, 0), [(-1,-1,-1),(-1,-1,1),(-1,1,1),(-1,1,-1)]),
            ((0, 1, 0), [(-1,1,-1),(-1,1,1),(1,1,1),(1,1,-1)]),
            ((0,-1, 0), [(-1,-1,-1),(1,-1,-1),(1,-1,1),(-1,-1,1)])
        ]

        for normal, vertices in faces:
            glNormal3f(*normal)

            for vx, vy, vz in vertices:
                glVertex3f(
                    x + vx * sx,
                    y + vy * sy,
                    z + vz * sz
                )

        glEnd()

    def draw(self):
        glPushMatrix()

        # Main equipment compartment
        self.draw_box(
            0, 0, 0,
            0.38, 0.32, 0.28,
            self.main_color
        )

        # Gold equipment cover
        self.draw_box(
            0, 0, 0.285,
            0.25, 0.20, 0.025,
            self.gold_color
        )

        # Blue optical sensor window
        self.draw_box(
            0.39, 0.08, 0.02,
            0.018, 0.12, 0.12,
            self.sensor_color
        )

        # Side equipment panels
        self.draw_box(
            -0.395, 0, 0,
            0.018, 0.19, 0.16,
            self.gold_color
        )

        glPopMatrix()
