from PySide6.QtWidgets import QApplication, QWidget, QHBoxLayout, QTextEdit
import sys

# Arranges widgets horizontally (left → right).
# Each widget takes one "column".
# Often used for toolbars, menus, or buttons in a row.

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QHBoxLayout Example")

        # Layout
        layout = QHBoxLayout()

        layout.addWidget(QTextEdit("column 1"))
        layout.addWidget(QTextEdit("column 2"))
        layout.addWidget(QTextEdit("column 3"))

        self.setLayout(layout)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.resize(1260, 750)
    window.showMaximized()
    sys.exit(app.exec())