from OpenGL.GL import *
from OpenGL.GLU import *

from app.visuals.earth_surface_renderer import EarthSurfaceRenderer
from app.visuals.atmosphere_renderer import AtmosphereRenderer
from app.visuals.earth_cloud_layer import EarthCloudLayer
from app.visuals.earth_lighting import EarthLighting
from app.visuals.orbiting_satellite import OrbitingSatellite


class EarthSatelliteRenderer:
    def __init__(self):
        self.earth = EarthSurfaceRenderer()
        self.atmosphere = AtmosphereRenderer()
        self.clouds = EarthCloudLayer()
        self.lighting = EarthLighting()
        self.satellite = OrbitingSatellite()

    def initialize(self):
        glEnable(GL_DEPTH_TEST)
        glEnable(GL_NORMALIZE)
        glShadeModel(GL_SMOOTH)

    def update(self, delta_time):
        self.earth.update(delta_time)
        self.clouds.update(delta_time)
        self.satellite.update(delta_time)

    def draw(self):
        glPushMatrix()

        # Directional sunlight
        self.lighting.enable()

        # Earth surface
        self.earth.draw()

        # Cloud shell
        self.clouds.draw()

        # Blue atmospheric glow
        self.lighting.disable()
        self.atmosphere.draw()

        # Orbiting satellite
        self.satellite.draw()

        glPopMatrix()

    def set_earth_speed(self, speed):
        self.earth.set_rotation_speed(speed)

    def set_satellite_speed(self, speed):
        self.satellite.orbit.set_speed(speed)

    def pause_satellite(self):
        self.satellite.orbit.pause()

    def resume_satellite(self):
        self.satellite.orbit.resume()
