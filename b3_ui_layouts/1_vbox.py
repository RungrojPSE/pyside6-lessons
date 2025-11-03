from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QTextEdit
import sys


# Arranges widgets vertically (top → bottom).
# Each widget takes one "row".
# Often used for stacked panels, buttons, or forms.

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QVBoxLayout Example")

        # Layout
        layout = QVBoxLayout()

        layout.addWidget(QTextEdit("Row 1"))
        layout.addWidget(QTextEdit("Row 2"))
        layout.addWidget(QTextEdit("Row 3"))

        self.setLayout(layout)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.resize(1260, 750)
    window.showMaximized()
    sys.exit(app.exec())