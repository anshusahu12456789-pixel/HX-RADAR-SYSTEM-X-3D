import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel
from PySide6.QtCore import Qt

app = QApplication(sys.argv)

window = QMainWindow()
window.setWindowTitle("HS RADAR SYSTEM X 3D")
window.showFullScreen()

label = QLabel("HS RADAR SYSTEM X 3D")
label.setAlignment(Qt.AlignmentFlag.AlignCenter)
label.setStyleSheet("""
    background-color: #050b08;
    color: #00ff88;
    font-size: 32px;
    font-weight: bold;
""")

window.setCentralWidget(label)
window.show()

sys.exit(app.exec())
