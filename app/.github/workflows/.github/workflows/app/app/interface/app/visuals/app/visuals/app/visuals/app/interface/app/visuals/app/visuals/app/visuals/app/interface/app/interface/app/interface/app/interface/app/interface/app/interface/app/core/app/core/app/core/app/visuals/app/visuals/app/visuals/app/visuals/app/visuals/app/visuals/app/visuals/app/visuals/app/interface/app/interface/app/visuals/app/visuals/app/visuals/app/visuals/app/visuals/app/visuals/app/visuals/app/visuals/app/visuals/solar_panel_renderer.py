from OpenGL.GL import *


class SolarPanelRenderer:
    def __init__(self):
        self.panel_color = (0.035, 0.12, 0.38)
        self.cell_color = (0.12, 0.48, 0.88)
        self.border_color = (0.78, 0.82, 0.9)

    def draw_panel(self, side=1):
        glPushMatrix()

        glTranslatef(side * 1.15, 0, 0)

        # Solar panel surface
        glColor3f(*self.panel_color)

        glBegin(GL_QUADS)
        glNormal3f(0, 0, 1)

        glVertex3f(-0.9, -0.65, 0)
        glVertex3f(0.9, -0.65, 0)
        glVertex3f(0.9, 0.65, 0)
        glVertex3f(-0.9, 0.65, 0)

        glEnd()

        # Individual photovoltaic cell divisions
        glColor3f(*self.cell_color)

        glBegin(GL_LINES)

        for column in range(1, 8):
            x = -0.9 + column * 0.225

            glVertex3f(x, -0.65, 0.008)
            glVertex3f(x, 0.65, 0.008)

        for row in range(1, 5):
            y = -0.65 + row * 0.26

            glVertex3f(-0.9, y, 0.008)
            glVertex3f(0.9, y, 0.008)

        glEnd()

        # Metallic panel border
        glColor3f(*self.border_color)

        glBegin(GL_LINE_LOOP)
        glVertex3f(-0.9, -0.65, 0.012)
        glVertex3f(0.9, -0.65, 0.012)
        glVertex3f(0.9, 0.65, 0.012)
        glVertex3f(-0.9, 0.65, 0.012)
        glEnd()

        glPopMatrix()

    def draw(self):
        self.draw_panel(-1)
        self.draw_panel(1)
