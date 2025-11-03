from PySide6.QtWidgets import QApplication, QWidget, QGridLayout, QTextEdit
import sys

# Arranges widgets in a flexible grid (rows × columns).
# You specify the row and column for each widget.
# You can also make widgets span multiple rows/columns.

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QGridLayout Example")

        # Layout
        layout = QGridLayout()

        layout.addWidget(QTextEdit("Top Left"), 0, 0)      # row 0, col 0
        layout.addWidget(QTextEdit("Top Right"), 0, 1)     # row 0, col 1
        layout.addWidget(QTextEdit("Bottom"), 1, 0, 1, 2)  # span 1 row, 2 cols


        self.setLayout(layout)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.resize(1260, 750)
    window.showMaximized()
    sys.exit(app.exec())