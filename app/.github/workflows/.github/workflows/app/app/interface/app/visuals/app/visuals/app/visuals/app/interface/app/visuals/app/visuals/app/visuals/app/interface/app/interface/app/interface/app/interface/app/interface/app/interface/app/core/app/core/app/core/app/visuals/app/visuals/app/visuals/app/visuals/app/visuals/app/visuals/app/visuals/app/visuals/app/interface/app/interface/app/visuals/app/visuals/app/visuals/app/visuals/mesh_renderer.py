import math

from OpenGL.GL import *


class MeshRenderer:

    def draw_model(
        self,
        model,
        position=(0, 0, 0),
        rotation=(0, 0, 0),
        scale=(1, 1, 1),
        color=(0.7, 0.8, 0.9)
    ):

        vertices = model["vertices"]
        faces = model["faces"]

        glPushMatrix()

        glTranslatef(*position)

        glRotatef(rotation[0], 1, 0, 0)
        glRotatef(rotation[1], 0, 1, 0)
        glRotatef(rotation[2], 0, 0, 1)

        glScalef(*scale)

        glColor3f(*color)

        glBegin(GL_TRIANGLES)

        for face in faces:

            points = [vertices[index] for index in face]

            a, b, c = points

            ux = b[0] - a[0]
            uy = b[1] - a[1]
            uz = b[2] - a[2]

            vx = c[0] - a[0]
            vy = c[1] - a[1]
            vz = c[2] - a[2]

            nx = uy * vz - uz * vy
            ny = uz * vx - ux * vz
            nz = ux * vy - uy * vx

            length = math.sqrt(
                nx * nx + ny * ny + nz * nz
            )

            if length > 0:
                glNormal3f(
                    nx / length,
                    ny / length,
                    nz / length
                )

            for vertex in points:
                glVertex3f(*vertex)

        glEnd()

        glPopMatrix()
