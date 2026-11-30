from pathlib import Path
from PIL import Image


class TextureManager:

    def __init__(self):

        self.asset_directory = (
            Path(__file__).parent / "assets" / "textures"
        )

        self.loaded_textures = {}

    def load_texture(self, filename):

        texture_path = self.asset_directory / filename

        if not texture_path.is_file():
            raise FileNotFoundError(
                f"Texture not found: {texture_path}"
            )

        image = Image.open(texture_path).convert("RGBA")

        self.loaded_textures[filename] = image

        return image

    def get_texture(self, filename):

        return self.loaded_textures.get(filename)

    def clear(self):

        self.loaded_textures.clear()
