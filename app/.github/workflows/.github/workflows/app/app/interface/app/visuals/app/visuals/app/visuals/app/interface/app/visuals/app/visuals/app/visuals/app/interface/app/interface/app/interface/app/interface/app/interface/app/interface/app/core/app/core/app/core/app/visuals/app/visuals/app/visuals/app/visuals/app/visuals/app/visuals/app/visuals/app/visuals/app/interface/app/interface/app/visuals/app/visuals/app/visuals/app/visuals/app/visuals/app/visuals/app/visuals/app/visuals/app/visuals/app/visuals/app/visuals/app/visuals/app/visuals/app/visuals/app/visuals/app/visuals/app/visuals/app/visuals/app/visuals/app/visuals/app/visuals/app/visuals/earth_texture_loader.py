from OpenGL.GL import *
from PIL import Image
from pathlib import Path


class EarthTextureLoader:
    def __init__(self):
        self.texture_id = None

    def load(self, image_path):
        path = Path(image_path)

        if not path.exists():
            print(f"Earth texture not found: {path}")
            return False

        try:
            image = Image.open(path).convert("RGB")
            image = image.transpose(Image.Transpose.FLIP_TOP_BOTTOM)

            width, height = image.size
            pixels = image.tobytes()

            texture = glGenTextures(1)
            glBindTexture(GL_TEXTURE_2D, texture)

            glTexParameteri(
                GL_TEXTURE_2D,
                GL_TEXTURE_MIN_FILTER,
                GL_LINEAR_MIPMAP_LINEAR
            )

            glTexParameteri(
                GL_TEXTURE_2D,
                GL_TEXTURE_MAG_FILTER,
                GL_LINEAR
            )

            glTexParameteri(
                GL_TEXTURE_2D,
                GL_TEXTURE_WRAP_S,
                GL_REPEAT
            )

            glTexParameteri(
                GL_TEXTURE_2D,
                GL_TEXTURE_WRAP_T,
                GL_CLAMP_TO_EDGE
            )

            glTexImage2D(
                GL_TEXTURE_2D,
                0,
                GL_RGB,
                width,
                height,
                0,
                GL_RGB,
                GL_UNSIGNED_BYTE,
                pixels
            )

            from OpenGL.GL.EXT.texture_filter_anisotropic import (
                GL_TEXTURE_MAX_ANISOTROPY_EXT
            )

            glGenerateMipmap(GL_TEXTURE_2D)

            self.texture_id = texture
            glBindTexture(GL_TEXTURE_2D, 0)

            return True

        except Exception as error:
            print(f"Earth texture loading failed: {error}")
            return False

    def get_texture(self):
        return self.texture_id
