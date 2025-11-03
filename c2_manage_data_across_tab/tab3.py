from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QCheckBox

class Tab3(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("This is Tab 3 content"))
        layout.addWidget(QCheckBox("Check me!"))
        self.setLayout(layout)