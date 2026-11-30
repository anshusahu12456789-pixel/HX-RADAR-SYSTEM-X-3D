from PySide6.QtWidgets import (
    QFrame,
    QVBoxLayout,
    QLabel
)

from PySide6.QtCore import Qt

from app.visuals.fighter_jet_widget import FighterJetWidget


class FighterJetPanel(QFrame):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setObjectName("fighterJetPanel")

        self.setStyleSheet("""
            QFrame#fighterJetPanel {
                background-color: #071321;
                border: 1px solid #168cff;
                border-radius: 12px;
            }

            QLabel {
                color: #58c7ff;
                background: transparent;
                border: none;
                font-size: 15px;
                font-weight: bold;
                padding: 8px;
            }
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(6)

        self.title = QLabel("FIGHTER AIRCRAFT")
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.jet_display = FighterJetWidget(self)
        self.jet_display.setMinimumSize(280, 220)

        layout.addWidget(self.title)
        layout.addWidget(self.jet_display, 1)

    def pause_jet(self):
        self.jet_display.pause_animation()

    def resume_jet(self):
        self.jet_display.resume_animation()

    def reset_jet(self):
        self.jet_display.reset_animation()
