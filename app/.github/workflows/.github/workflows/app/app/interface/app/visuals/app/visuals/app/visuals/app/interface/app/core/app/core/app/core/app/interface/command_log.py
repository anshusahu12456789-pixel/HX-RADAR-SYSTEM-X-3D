from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QTextEdit


class CommandLog(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        title = QLabel("SYSTEM COMMAND LOG")
        title.setStyleSheet("""
            color: #00ff88;
            font-size: 20px;
            font-weight: bold;
        """)

        self.log_display = QTextEdit()
        self.log_display.setReadOnly(True)

        self.log_display.setStyleSheet("""
            background-color: #020b08;
            color: #00ff88;
            border: 1px solid #00ff88;
            font-size: 13px;
        """)

        layout.addWidget(title)
        layout.addWidget(self.log_display)

        self.setStyleSheet("background-color: #07110e;")

    def add_log(self, message):
        self.log_display.append(message)
