import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem,
    QLabel, QLineEdit, QPushButton, QFormLayout, QFrame,
    QComboBox, QMenuBar, QMessageBox, QTableWidget,
    QTableWidgetItem, QHeaderView, QListWidget, QHBoxLayout,
    QScrollArea, QTextEdit
)
from PySide6.QtCore import Qt


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QSplitter Example")
        
        
        splitter2 = QSplitter(Qt.Vertical)
        splitter2.addWidget(QTextEdit("Top"))
        splitter2.addWidget(QTextEdit("Bottom"))
        splitter2.setSizes([300, 100])

        splitter1 = QSplitter(Qt.Horizontal)
        splitter1.addWidget(QTextEdit("Left"))
        splitter1.addWidget(splitter2) # Right
        splitter1.setSizes([100, 300])
        
        # Layout
        layout = QVBoxLayout()
        layout.addWidget(splitter1)
        self.setLayout(layout)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.resize(1260, 750)
    window.show()
    sys.exit(app.exec())
