import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QMdiArea, QMdiSubWindow, QTextEdit, QPushButton

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QMdiArea Example")
        self.setGeometry(100, 100, 800, 600)

        # Create the MDI Area
        self.mdi_area = QMdiArea()
        self.setCentralWidget(self.mdi_area)

        # Add a subwindow
        self.add_subwindow()

    def add_subwindow(self):
        sub = QMdiSubWindow()
        text_edit = QTextEdit()
        sub.setWidget(text_edit)
        sub.setWindowTitle("Subwindow 1")
        self.mdi_area.addSubWindow(sub)
        sub.show()

app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec())
