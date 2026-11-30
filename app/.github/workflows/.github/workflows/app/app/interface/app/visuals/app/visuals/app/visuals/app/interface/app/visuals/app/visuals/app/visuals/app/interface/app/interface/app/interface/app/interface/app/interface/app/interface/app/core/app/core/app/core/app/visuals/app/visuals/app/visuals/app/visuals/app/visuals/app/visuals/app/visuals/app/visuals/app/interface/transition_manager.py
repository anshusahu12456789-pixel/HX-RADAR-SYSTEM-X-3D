from PySide6.QtCore import QObject, QPropertyAnimation
from PySide6.QtWidgets import QGraphicsOpacityEffect


class TransitionManager(QObject):

    def __init__(self, widget):

        super().__init__(widget)

        self.widget = widget

        self.opacity_effect = QGraphicsOpacityEffect(
            self.widget
        )

        self.widget.setGraphicsEffect(
            self.opacity_effect
        )

        self.animation = None

    def fade(self, start, end, duration=500):

        self.animation = QPropertyAnimation(
            self.opacity_effect,
            b"opacity",
            self
        )

        self.animation.setDuration(duration)
        self.animation.setStartValue(start)
        self.animation.setEndValue(end)

        self.animation.start()

    def fade_in(self, duration=500):

        self.fade(0.0, 1.0, duration)

    def fade_out(self, duration=500):

        self.fade(1.0, 0.0, duration)
