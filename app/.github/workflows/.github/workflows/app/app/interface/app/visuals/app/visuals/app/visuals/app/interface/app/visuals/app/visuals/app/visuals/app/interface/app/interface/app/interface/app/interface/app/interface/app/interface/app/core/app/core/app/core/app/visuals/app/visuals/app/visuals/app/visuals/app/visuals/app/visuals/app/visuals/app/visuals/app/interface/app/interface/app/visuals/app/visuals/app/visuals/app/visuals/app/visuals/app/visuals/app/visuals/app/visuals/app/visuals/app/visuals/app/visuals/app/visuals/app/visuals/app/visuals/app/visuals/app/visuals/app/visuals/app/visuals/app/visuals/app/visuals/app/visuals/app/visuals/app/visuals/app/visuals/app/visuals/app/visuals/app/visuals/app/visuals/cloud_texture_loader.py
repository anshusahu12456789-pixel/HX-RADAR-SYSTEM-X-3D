from pathlib import Path
from PIL import Image
from OpenGL.GL import *


class CloudTextureLoader:
    def __init__(self):
        self.texture_id = None

    def load(self, image_path):
        path = Path(image_path)

        if not path.exists():
            raise FileNotFoundError(
                f"Cloud texture not found: {path}"
            )

        image = Image.open(path).convert("RGBA")
        image = image.transpose(
            Image.Transpose.FLIP_TOP_BOTTOM
        )

        width, height = image.size
        pixels = image.tobytes()

        texture = glGenTextures(1)
        glBindTexture(GL_TEXTURE_2D, texture)

        glTexParameteri(
            GL_TEXTURE_2D,
            GL_TEXTURE_MIN_FILTER,
            GL_LINEAR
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
            GL_RGBA,
            width,
            height,
            0,
            GL_RGBA,
            GL_UNSIGNED_BYTE,
            pixels
        )

        self.texture_id = texture
        return texture

    def unload(self):
        if self.texture_id is not None:
            glDeleteTextures([self.texture_id])
            self.texture_id = None
