from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem,
    QTabWidget, QTextEdit, QFrame, QMenuBar, QMenu,
    QStatusBar, QToolBar, QLabel, QPushButton, QMdiArea, QMdiSubWindow, QTabBar
)
from PySide6.QtCore import Qt
import sys

class TestView(QMdiSubWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Problem definition")
        self.setAttribute(Qt.WA_DeleteOnClose)
        
        text_edit = QWidget()
        text_layout = QVBoxLayout(text_edit)
        text_layout.addWidget(QPushButton("define compounds"))
        
        self.setWidget(text_edit)


if __name__ == "__main__":
    app = QApplication([])
    main_win = QMainWindow()
    mdi_area = QMdiArea()
    main_win.setCentralWidget(mdi_area)

    sub_win = TestView()
    sub_win.setWindowFlags(Qt.FramelessWindowHint)
    mdi_area.addSubWindow(sub_win)
    sub_win.showMaximized()

    main_win.show()
    app.exec()
    
    
# python -m views.qmdisubwindow_test