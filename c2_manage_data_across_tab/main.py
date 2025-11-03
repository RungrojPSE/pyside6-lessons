import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QTabWidget
from tab1 import Tab1
from tab2 import Tab2
from tab3 import Tab3

from data_store import DataStore
from PySide6.QtGui import QFont

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Shared Variable Tab Application")
        self.setGeometry(100, 100, 600, 400)

        # Create data store
        self.data_store = DataStore()

        # Create the tab widget
        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)

        # Initialize tabs and pass data store
        self.tab1 = Tab1(self.data_store)
        self.tab2 = Tab2(self.data_store)
        self.tab3 = Tab3()
        self.tabs.addTab(self.tab1, "Tab 1")
        self.tabs.addTab(self.tab2, "Tab 2")
        self.tabs.addTab(self.tab3, "Tab 3")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    font = QFont("Cambria", 14)
    font.setBold(True)
    app.setFont(font)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
    
    
# python .\main.py