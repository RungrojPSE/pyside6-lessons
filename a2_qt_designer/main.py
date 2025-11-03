"""
The designer is at
...\.conda\Lib\site-packages\PySide6\designer.exe

Can open via
pyside6-designer

Convert `.ui` file into `.py`
pyside6-uic test.ui -o test_ui.py
"""

from PySide6.QtWidgets import QApplication, QMainWindow
from test_ui import Ui_MainWindow

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        # Connect signals here, e.g.:
        self.ui.pushButton.clicked.connect(self.on_click)

    def on_click(self):
        self.ui.label.setText("Button clicked!")

app = QApplication([])
window = MainWindow()
window.show()
app.exec()
