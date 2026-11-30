from PySide6.QtWidgets import (
    QFrame,
    QVBoxLayout,
    QHBoxLayout,
    QLabel
)
from PySide6.QtCore import Qt

from app.visuals.live_graph import LiveGraph


class AnalyticsPanel(QFrame):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setObjectName("analyticsPanel")

        self.setStyleSheet("""
            QFrame#analyticsPanel {
                background-color: #071321;
                border: 1px solid #00cfff;
                border-radius: 12px;
            }

            QLabel {
                color: #53dcff;
                background: transparent;
                border: none;
                font-size: 14px;
                font-weight: bold;
                padding: 5px;
            }
        """)

        root = QVBoxLayout(self)
        root.setContentsMargins(10, 8, 10, 8)

        title = QLabel("LIVE ANALYTICAL MONITORING")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        root.addWidget(title)

        graphs = QHBoxLayout()
        graphs.setSpacing(10)

        self.distance_graph = LiveGraph()
        self.angle_graph = LiveGraph()
        self.detection_graph = LiveGraph()

        graphs.addWidget(
            self._make_graph("DISTANCE ANALYSIS", self.distance_graph)
        )

        graphs.addWidget(
            self._make_graph("ANGLE ANALYSIS", self.angle_graph)
        )

        graphs.addWidget(
            self._make_graph("DETECTION HISTORY", self.detection_graph)
        )

        root.addLayout(graphs)

    def _make_graph(self, title, graph):
        container = QFrame()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(4, 4, 4, 4)

        label = QLabel(title)
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        graph.setMinimumHeight(130)

        layout.addWidget(label)
        layout.addWidget(graph)

        return container
