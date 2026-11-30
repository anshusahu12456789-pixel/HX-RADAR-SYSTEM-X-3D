from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
import random


class EarthTextureGenerator:
    def __init__(self, width=2048, height=1024):
        self.width = width
        self.height = height

    def point(self, lon, lat):
        x = (lon + 180) / 360 * self.width
        y = (90 - lat) / 180 * self.height
        return int(x), int(y)

    def generate(self, output_path):
        random.seed(42)

        image = Image.new(
            "RGB",
            (self.width, self.height),
            (8, 48, 112)
        )

        draw = ImageDraw.Draw(image)

        # Ocean colour variations
        for _ in range(18000):
            x = random.randrange(self.width)
            y = random.randrange(self.height)

            draw.point(
                (x, y),
                fill=(
                    random.randint(5, 20),
                    random.randint(45, 85),
                    random.randint(105, 155)
                )
            )

        # Approximate continent outlines
        continents = [
            [
                (-168, 70), (-140, 72), (-120, 60),
                (-105, 50), (-125, 30), (-110, 20),
                (-98, 15), (-82, 8), (-78, 25),
                (-65, 45), (-80, 55), (-100, 65),
                (-130, 72)
            ],
            [
                (-82, 12), (-70, 8), (-58, -5),
                (-50, -20), (-58, -35), (-68, -55),
                (-75, -40), (-80, -15)
            ],
            [
                (-18, 36), (5, 37), (30, 30),
                (45, 10), (35, -10), (25, -35),
                (10, -35), (-5, -20), (-15, 5)
            ],
            [
                (-10, 72), (20, 72), (45, 60),
                (60, 50), (45, 35), (30, 40),
                (10, 50)
            ],
            [
                (30, 70), (60, 75), (100, 65),
                (140, 55), (160, 45), (145, 30),
                (120, 20), (110, 5), (95, 5),
                (80, 20), (65, 25), (50, 40)
            ],
            [
                (112, -10), (135, -12), (153, -25),
                (145, -40), (125, -44), (113, -30)
            ],
            [
                (45, -13), (50, -25), (48, -26),
                (44, -17)
            ],
            [
                (-180, -65), (-120, -72), (-60, -68),
                (0, -75), (60, -68), (120, -72),
                (180, -65), (180, -90), (-180, -90)
            ]
        ]

        for continent in continents:
            coordinates = [
                self.point(lon, lat)
                for lon, lat in continent
            ]

            draw.polygon(
                coordinates,
                fill=(65, 112, 67)
            )

            draw.line(
                coordinates + [coordinates[0]],
                fill=(104, 143, 83),
                width=4
            )

        # Polar ice
        draw.rectangle(
            (0, 0, self.width, 45),
            fill=(195, 218, 230)
        )

        draw.rectangle(
            (0, self.height - 45, self.width, self.height),
            fill=(220, 232, 238)
        )

        # Soften geographical edges
        image = image.filter(
            ImageFilter.GaussianBlur(radius=1.2)
        )

        output = Path(output_path)
        output.parent.mkdir(parents=True, exist_ok=True)

        image.save(
            output,
            "JPEG",
            quality=94
        )

        return str(output)
