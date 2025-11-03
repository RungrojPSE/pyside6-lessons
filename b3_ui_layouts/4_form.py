from PySide6.QtWidgets import QApplication, QWidget, QFormLayout, QTextEdit, QLineEdit, QPushButton
from PySide6.QtGui import QFont
import sys

# Special layout for label–field pairs (like forms).
# Think of it as two columns:
# left column = labels
# right column = input widgets

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QGridLayout Example")

        # Layout
        layout = QFormLayout()

        layout.addRow("Name:", QLineEdit())
        layout.addRow("Email:", QLineEdit())
        layout.addRow("Password:", QLineEdit())
        layout.addRow(QPushButton("Submit"))

        self.setLayout(layout)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 14))
    window = MainWindow()
    window.resize(1260, 750)
    window.showMaximized()
    sys.exit(app.exec())