from pathlib import Path

from PIL import Image


class EarthTexture:

    def __init__(self):

        self.texture_directory = (
            Path(__file__).parent / "assets"
        )

        self.earth_map = (
            self.texture_directory / "earth_day.jpg"
        )

        self.cloud_map = (
            self.texture_directory / "earth_clouds.png"
        )

    def load_earth_texture(self):

        if self.earth_map.exists():
            return Image.open(
                self.earth_map
            ).convert("RGB")

        return None

    def load_cloud_texture(self):

        if self.cloud_map.exists():
            return Image.open(
                self.cloud_map
            ).convert("RGBA")

        return None

    def textures_available(self):

        return (
            self.earth_map.exists()
            and self.cloud_map.exists()
        )
