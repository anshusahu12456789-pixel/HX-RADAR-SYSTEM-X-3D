from PySide6.QtWidgets import (
    QWidget, QHBoxLayout, QLabel,
    QPushButton, QComboBox
)

from PySide6.QtCore import Signal


class ConnectionStatus(QWidget):

    connect_requested = Signal(str)
    disconnect_requested = Signal()

    def __init__(self):
        super().__init__()

        layout = QHBoxLayout(self)

        self.status = QLabel("● DISCONNECTED")
        self.status.setStyleSheet(
            "color: #ff3333; font-weight: bold;"
        )

        self.port_selector = QComboBox()
        self.port_selector.setPlaceholderText("Select COM Port")

        self.connect_button = QPushButton("CONNECT")
        self.disconnect_button = QPushButton("DISCONNECT")

        self.connect_button.setStyleSheet(
            "background-color: #087b45; color: white;"
        )

        self.disconnect_button.setStyleSheet(
            "background-color: #a52a2a; color: white;"
        )

        self.connect_button.clicked.connect(
            self.request_connection
        )

        self.disconnect_button.clicked.connect(
            self.disconnect_requested.emit
        )

        layout.addWidget(self.status)
        layout.addWidget(self.port_selector)
        layout.addWidget(self.connect_button)
        layout.addWidget(self.disconnect_button)

    def set_ports(self, ports):

        self.port_selector.clear()
        self.port_selector.addItems(ports)

    def request_connection(self):

        port = self.port_selector.currentText()

        if port:
            self.connect_requested.emit(port)

    def set_connected(self, connected):

        if connected:
            self.status.setText("● CONNECTED")
            self.status.setStyleSheet(
                "color: #00ff66; font-weight: bold;"
            )
        else:
            self.status.setText("● DISCONNECTED")
            self.status.setStyleSheet(
                "color: #ff3333; font-weight: bold;"
            )
