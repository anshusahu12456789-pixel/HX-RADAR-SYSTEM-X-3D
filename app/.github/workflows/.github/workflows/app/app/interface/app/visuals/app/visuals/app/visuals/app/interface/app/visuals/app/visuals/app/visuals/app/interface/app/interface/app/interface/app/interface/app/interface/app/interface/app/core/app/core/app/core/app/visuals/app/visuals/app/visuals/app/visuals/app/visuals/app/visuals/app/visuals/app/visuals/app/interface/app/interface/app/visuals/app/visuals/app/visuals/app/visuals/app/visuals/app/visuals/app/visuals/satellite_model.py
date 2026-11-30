from OpenGL.GL import *


class SatelliteModel:
    def __init__(self):
        self.body_color = (0.72, 0.75, 0.82)
        self.panel_color = (0.08, 0.35, 0.72)
        self.frame_color = (0.82, 0.72, 0.42)

    def draw_box(self, x, y, z, sx, sy, sz, color):
        glColor3f(*color)

        faces = [
            ((0, 0, 1), [(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]),
            ((0, 0,-1), [(-1,-1,-1),(-1,1,-1),(1,1,-1),(1,-1,-1)]),
            ((1, 0, 0), [(1,-1,-1),(1,1,-1),(1,1,1),(1,-1,1)]),
            ((-1,0, 0), [(-1,-1,-1),(-1,-1,1),(-1,1,1),(-1,1,-1)]),
            ((0, 1, 0), [(-1,1,-1),(-1,1,1),(1,1,1),(1,1,-1)]),
            ((0,-1, 0), [(-1,-1,-1),(1,-1,-1),(1,-1,1),(-1,-1,1)])
        ]

        glBegin(GL_QUADS)
        for normal, vertices in faces:
            glNormal3f(*normal)
            for vx, vy, vz in vertices:
                glVertex3f(
                    x + vx * sx,
                    y + vy * sy,
                    z + vz * sz
                )
        glEnd()

    def draw_panel(self, side):
        glPushMatrix()
        glTranslatef(side * 1.15, 0, 0)

        glColor3f(*self.panel_color)
        glBegin(GL_QUADS)
        glNormal3f(0, 0, 1)
        glVertex3f(-0.9, -0.65, 0)
        glVertex3f(0.9, -0.65, 0)
        glVertex3f(0.9, 0.65, 0)
        glVertex3f(-0.9, 0.65, 0)
        glEnd()

        glColor3f(0.35, 0.75, 1.0)
        glBegin(GL_LINES)

        for i in range(-3, 4):
            x = i * 0.225
            glVertex3f(x, -0.65, 0.006)
            glVertex3f(x, 0.65, 0.006)

        for i in range(-2, 3):
            y = i * 0.216
            glVertex3f(-0.9, y, 0.006)
            glVertex3f(0.9, y, 0.006)

        glEnd()
        glPopMatrix()

    def draw_antenna(self):
        glColor3f(*self.frame_color)
        glBegin(GL_LINES)
        glVertex3f(0, 0.35, 0)
        glVertex3f(0, 0.95, 0)
        glVertex3f(0, 0.95, 0)
        glVertex3f(0.22, 1.05, 0)
        glEnd()

        # Small octahedron antenna tip (no GLUT required)
        glPushMatrix()
        glTranslatef(0.22, 1.05, 0)
        glScalef(0.055, 0.055, 0.055)
        glColor3f(0.95, 0.95, 1.0)

        glBegin(GL_TRIANGLES)
        points = [
            (1,0,0), (-1,0,0), (0,1,0),
            (0,-1,0), (0,0,1), (0,0,-1)
        ]
        triangles = [
            (0,2,4), (2,1,4), (1,3,4), (3,0,4),
            (2,0,5), (1,2,5), (3,1,5), (0,3,5)
        ]

        for triangle in triangles:
            for index in triangle:
                glVertex3f(*points[index])
        glEnd()

        glPopMatrix()

    def draw(self):
        glPushMatrix()

        self.draw_box(
            0, 0, 0,
            0.38, 0.32, 0.28,
            self.body_color
        )

        self.draw_box(
            0, 0, 0.29,
            0.25, 0.20, 0.035,
            self.frame_color
        )

        self.draw_panel(-1)
        self.draw_panel(1)
        self.draw_antenna()

        glPopMatrix()
