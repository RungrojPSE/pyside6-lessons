import sys
from PySide6.QtWidgets import QApplication, QWidget, QTextEdit, QSplitter, QVBoxLayout
from PySide6.QtCore import Qt


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QSplitter Example")

        # Create widgets
        editor1 = QTextEdit("Left/Top Panel")
        editor2 = QTextEdit("Right/Bottom Panel")

        # Create splitter
        # splitter = QSplitter(Qt.Horizontal)  # Horizontal = left and right
        splitter = QSplitter(Qt.Vertical) # Vertical = top and bottom

        splitter.addWidget(editor1)
        splitter.addWidget(editor2)

        # Optional: set initial sizes
        splitter.setSizes([200, 400])

        # Layout
        layout = QVBoxLayout()
        layout.addWidget(splitter)
        self.setLayout(layout)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.resize(1260, 750)
    window.show()
    sys.exit(app.exec())
