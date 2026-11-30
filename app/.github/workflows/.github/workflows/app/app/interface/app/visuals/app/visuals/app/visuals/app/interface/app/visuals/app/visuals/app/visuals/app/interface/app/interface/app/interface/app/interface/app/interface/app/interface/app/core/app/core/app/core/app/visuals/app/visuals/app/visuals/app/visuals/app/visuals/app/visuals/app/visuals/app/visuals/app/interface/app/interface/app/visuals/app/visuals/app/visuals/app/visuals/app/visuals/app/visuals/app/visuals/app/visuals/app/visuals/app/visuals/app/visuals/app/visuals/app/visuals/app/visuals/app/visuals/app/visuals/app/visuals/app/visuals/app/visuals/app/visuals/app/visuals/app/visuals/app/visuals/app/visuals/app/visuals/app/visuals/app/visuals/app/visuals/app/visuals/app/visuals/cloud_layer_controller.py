from pathlib import Path

from app.visuals.cloud_texture_generator import CloudTextureGenerator
from app.visuals.cloud_texture_loader import CloudTextureLoader
from app.visuals.textured_cloud_renderer import TexturedCloudRenderer


class CloudLayerController:
    def __init__(self):
        self.loader = CloudTextureLoader()
        self.renderer = None
        self.texture_path = (
            Path(__file__).parent
            / "assets"
            / "earth_clouds.png"
        )

    def initialize(self):
        if not self.texture_path.exists():
            generator = CloudTextureGenerator()
            generator.generate(self.texture_path)

        texture_id = self.loader.load(self.texture_path)

        self.renderer = TexturedCloudRenderer(
            texture_id=texture_id,
            radius=2.045
        )

        self.renderer.initialize()

    def update(self, delta_time):
        if self.renderer is not None:
            self.renderer.update(delta_time)

    def draw(self):
        if self.renderer is not None:
            self.renderer.draw()

    def cleanup(self):
        if self.renderer is not None:
            self.renderer.cleanup()
            self.renderer = None

        self.loader.unload()
