import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QGridLayout, QFormLayout, QPushButton, QLineEdit, QLabel
)


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Combined Layout Example")
        self.resize(700, 400)

        # --- Sidebar (VBoxLayout) ---
        sidebar_layout = QVBoxLayout()
        sidebar_layout.addWidget(QPushButton("Home"))
        sidebar_layout.addWidget(QPushButton("Settings"))
        sidebar_layout.addWidget(QPushButton("About"))
        sidebar_layout.addStretch()  # pushes buttons up, leaves space below

        # --- Form (FormLayout) ---
        form_layout = QFormLayout()
        form_layout.addRow("Name:", QLineEdit())
        form_layout.addRow("Email:", QLineEdit())
        form_layout.addRow("Password:", QLineEdit())

        # --- Main Grid Layout ---
        main_grid = QGridLayout()
        main_grid.addWidget(QLabel("Top Left Widget"), 0, 0)
        main_grid.addWidget(QLabel("Top Right Widget"), 0, 1)
        main_grid.addLayout(form_layout, 1, 0, 1, 2)  # form spans 2 columns

        # --- Combine Sidebar + Main Content (HBoxLayout) ---
        main_layout = QHBoxLayout()
        main_layout.addLayout(sidebar_layout, 1)  # stretch factor 1
        main_layout.addLayout(main_grid, 3)       # stretch factor 3 (bigger)

        self.setLayout(main_layout)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    # window.resize(1260, 750)
    window.showMaximized()
    sys.exit(app.exec())
