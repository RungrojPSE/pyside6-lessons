from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton

class Tab1(QWidget):
    def __init__(self, data_store):
        super().__init__()
        self.data_store = data_store
        self.layout = QVBoxLayout()
        self.label = QLabel(f"Counter: {self.data_store.counter}")
        self.button = QPushButton("Increment Counter")
        self.button.clicked.connect(self.increment_counter)
        self.layout.addWidget(self.label)
        self.layout.addWidget(self.button)
        self.setLayout(self.layout)

        # Connect to data store signal
        self.data_store.counter_updated.connect(self.update_label)

    def increment_counter(self):
        self.data_store.set_counter(self.data_store.counter + 1)

    def update_label(self, value):
        self.label.setText(f"Counter: {value}")