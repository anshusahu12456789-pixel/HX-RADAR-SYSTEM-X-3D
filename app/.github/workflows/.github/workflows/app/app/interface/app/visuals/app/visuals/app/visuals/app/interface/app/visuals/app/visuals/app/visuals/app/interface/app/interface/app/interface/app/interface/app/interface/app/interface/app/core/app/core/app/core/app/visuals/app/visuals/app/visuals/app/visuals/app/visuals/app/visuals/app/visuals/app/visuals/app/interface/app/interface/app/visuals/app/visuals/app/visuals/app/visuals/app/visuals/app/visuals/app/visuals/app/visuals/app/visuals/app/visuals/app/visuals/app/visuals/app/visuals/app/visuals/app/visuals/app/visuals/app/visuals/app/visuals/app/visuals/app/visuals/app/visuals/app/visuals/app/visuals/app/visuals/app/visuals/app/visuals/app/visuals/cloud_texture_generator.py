from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
import random


class CloudTextureGenerator:
    def __init__(self, width=2048, height=1024):
        self.width = width
        self.height = height

    def generate(self, output_path):
        random.seed(24)

        image = Image.new(
            "RGBA",
            (self.width, self.height),
            (255, 255, 255, 0)
        )

        draw = ImageDraw.Draw(image)

        # Build soft cloud formations
        for _ in range(450):
            x = random.randint(0, self.width)
            y = random.randint(70, self.height - 70)

            radius_x = random.randint(12, 65)
            radius_y = random.randint(5, 28)

            alpha = random.randint(25, 100)

            draw.ellipse(
                (
                    x - radius_x,
                    y - radius_y,
                    x + radius_x,
                    y + radius_y
                ),
                fill=(235, 245, 255, alpha)
            )

        # Add smaller cloud details
        for _ in range(900):
            x = random.randint(0, self.width)
            y = random.randint(70, self.height - 70)

            radius = random.randint(2, 9)

            draw.ellipse(
                (
                    x - radius,
                    y - radius,
                    x + radius,
                    y + radius
                ),
                fill=(255, 255, 255, random.randint(20, 65))
            )

        image = image.filter(
            ImageFilter.GaussianBlur(radius=7)
        )

        output = Path(output_path)
        output.parent.mkdir(parents=True, exist_ok=True)

        image.save(output, "PNG")

        return str(output)
