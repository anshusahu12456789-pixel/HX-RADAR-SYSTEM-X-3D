import math

from OpenGL.GL import *


class SolarPanelGlow:
    def __init__(self):
        self.time = 0.0
        self.base_intensity = 0.35

    def update(self, delta_time):
        self.time += delta_time

    def draw(self, draw_panel_geometry):
        if draw_panel_geometry is None:
            return

        pulse = (
            math.sin(self.time * 2.0) + 1.0
        ) * 0.5

        intensity = self.base_intensity + pulse * 0.25

        glPushAttrib(
            GL_ENABLE_BIT |
            GL_COLOR_BUFFER_BIT |
            GL_CURRENT_BIT
        )

        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE)

        glDisable(GL_LIGHTING)
        glColor4f(
            0.05,
            0.55,
            1.0,
            intensity
        )

        draw_panel_geometry()

        glDisable(GL_BLEND)
        glPopAttrib()
