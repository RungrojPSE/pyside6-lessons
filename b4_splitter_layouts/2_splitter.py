import sys
from PySide6.QtWidgets import QApplication, QWidget, QTextEdit, QSplitter, QVBoxLayout
from PySide6.QtCore import Qt


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QSplitter Example")

        splitter1 = QSplitter(Qt.Horizontal)
        splitter1.addWidget(QTextEdit("Left"))
        splitter1.addWidget(QTextEdit("Middle"))
        splitter1.setSizes([100, 200])
        
        splitter2 = QSplitter(Qt.Vertical)
        splitter2.addWidget(splitter1)
        splitter2.addWidget(QTextEdit("Bottom"))
        splitter2.setSizes([300, 100])

        # Layout
        layout = QVBoxLayout()
        layout.addWidget(splitter2)
        self.setLayout(layout)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.resize(1260, 750)
    window.show()
    sys.exit(app.exec())
