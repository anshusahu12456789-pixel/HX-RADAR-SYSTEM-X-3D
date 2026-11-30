from OpenGL.GL import *

from app.visuals.satellite_assembly import SatelliteAssembly
from app.visuals.satellite_orbit_controller import SatelliteOrbitController


class OrbitingSatellite:
    def __init__(self):
        self.model = SatelliteAssembly()
        self.orbit = SatelliteOrbitController()

    def update(self, delta_time):
        self.orbit.update(delta_time)

    def draw(self):
        x, y, z = self.orbit.get_position()

        glPushMatrix()

        # Move satellite along its calculated orbit
        glTranslatef(x, y, z)

        # Keep solar panels oriented across the orbit
        glRotatef(self.orbit.orbit_angle + 90, 0, 0, 1)

        # Draw the complete satellite
        self.model.draw()

        glPopMatrix()
