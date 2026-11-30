from pathlib import Path


class ModelLoader:

    def __init__(self):

        self.asset_directory = (
            Path(__file__).parent / "assets" / "models"
        )

    def load_obj(self, filename):

        model_path = self.asset_directory / filename

        if not model_path.is_file():
            raise FileNotFoundError(
                f"3D model not found: {model_path}"
            )

        vertices = []
        faces = []

        with model_path.open(
            "r", encoding="utf-8"
        ) as model_file:

            for line in model_file:

                parts = line.strip().split()

                if not parts:
                    continue

                if parts[0] == "v" and len(parts) >= 4:

                    vertices.append((
                        float(parts[1]),
                        float(parts[2]),
                        float(parts[3])
                    ))

                elif parts[0] == "f" and len(parts) >= 4:

                    face = []

                    for item in parts[1:]:

                        vertex_index = int(
                            item.split("/")[0]
                        )

                        if vertex_index < 0:
                            vertex_index = (
                                len(vertices) + vertex_index
                            )
                        else:
                            vertex_index -= 1

                        face.append(vertex_index)

                    for i in range(1, len(face) - 1):

                        faces.append((
                            face[0],
                            face[i],
                            face[i + 1]
                        ))

        return {
            "vertices": vertices,
            "faces": faces
        }
