from OpenGL.GL import *

from app.visuals.satellite_body import SatelliteBody
from app.visuals.solar_panel_renderer import SolarPanelRenderer
from app.visuals.satellite_frame import SatelliteFrame
from app.visuals.satellite_antenna import SatelliteAntenna


class SatelliteAssembly:
    def __init__(self):
        self.body = SatelliteBody()
        self.panels = SolarPanelRenderer()
        self.frame = SatelliteFrame()
        self.antenna = SatelliteAntenna()

    def draw(self):
        glPushMatrix()

        # Metallic support structure
        self.frame.draw()

        # Central satellite equipment body
        self.body.draw()

        # Left and right solar panels
        self.panels.draw()

        # Communication dish
        self.antenna.draw()

        glPopMatrix()
