from pathlib import Path

from OpenGL.GL import *

from app.visuals.earth_surface_renderer import EarthSurfaceRenderer
from app.visuals.atmosphere_renderer import AtmosphereRenderer
from app.visuals.earth_cloud_layer import EarthCloudLayer
from app.visuals.earth_lighting import EarthLighting
from app.visuals.orbiting_satellite import OrbitingSatellite
from app.visuals.earth_texture_loader import EarthTextureLoader
from app.visuals.earth_texture_generator import EarthTextureGenerator


class EarthSatelliteRenderer:
    def __init__(self):
        self.earth = EarthSurfaceRenderer()
        self.atmosphere = AtmosphereRenderer()
        self.clouds = EarthCloudLayer()
        self.lighting = EarthLighting()
        self.satellite = OrbitingSatellite()

        self.texture_loader = EarthTextureLoader()
        self.texture_loaded = False

        self.asset_directory = (
            Path(__file__).parent / "assets"
        )

    def initialize(self):
        glEnable(GL_DEPTH_TEST)
        glEnable(GL_NORMALIZE)
        glShadeModel(GL_SMOOTH)

        texture_path = (
            self.asset_directory / "earth_day.jpg"
        )

        if not texture_path.exists():
            generator = EarthTextureGenerator()
            generator.generate(texture_path)

        self.texture_loaded = self.texture_loader.load(
            texture_path
        )

        if self.texture_loaded:
            self.earth.set_texture(
                self.texture_loader.get_texture()
            )

    def update(self, delta_time):
        self.earth.update(delta_time)
        self.clouds.update(delta_time)
        self.satellite.update(delta_time)

    def draw(self):
        glPushMatrix()

        self.lighting.enable()
        self.earth.draw()

        self.clouds.draw()

        self.lighting.disable()
        self.atmosphere.draw()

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
