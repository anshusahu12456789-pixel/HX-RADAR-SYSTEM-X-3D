from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QPen, QColor, QFont
from PySide6.QtCore import Qt


class LiveGraph(QWidget):

    def __init__(self, title, color="#00ff88"):
        super().__init__()

        self.title = title
        self.graph_color = QColor(color)
        self.values = []

        self.setMinimumHeight(180)

    def add_value(self, value):

        self.values.append(float(value))

        if len(self.values) > 100:
            self.values.pop(0)

        self.update()

    def paintEvent(self, event):

        painter = QPainter(self)
        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        painter.fillRect(
            self.rect(),
            QColor("#06101a")
        )

        painter.setPen(self.graph_color)
        painter.setFont(QFont("Arial", 12, QFont.Weight.Bold))

        painter.drawText(12, 22, self.title)

        width = self.width()
        height = self.height()

        painter.setPen(QPen(QColor("#244052"), 1))

        for i in range(1, 5):
            y = int(i * height / 5)
            painter.drawLine(10, y, width - 10, y)

        if len(self.values) < 2:
            painter.end()
            return

        maximum = max(max(self.values), 1)

        points = []

        for i, value in enumerate(self.values):

            x = 10 + i * (width - 20) / max(
                len(self.values) - 1, 1
            )

            y = height - 15 - (
                value / maximum
            ) * (height - 50)

            points.append((int(x), int(y)))

        painter.setPen(
            QPen(self.graph_color, 2)
        )

        for i in range(len(points) - 1):

            painter.drawLine(
                points[i][0],
                points[i][1],
                points[i + 1][0],
                points[i + 1][1]
            )

        painter.end()
