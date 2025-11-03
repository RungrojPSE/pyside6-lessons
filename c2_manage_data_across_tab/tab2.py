from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit

class Tab2(QWidget):
    def __init__(self, data_store):
        super().__init__()
        self.data_store = data_store
        self.layout = QVBoxLayout()
        self.label = QLabel(f"Counter: {self.data_store.counter}")
        self.input = QLineEdit("Enter a number")
        self.input.returnPressed.connect(self.set_counter)
        self.layout.addWidget(self.label)
        self.layout.addWidget(self.input)
        self.setLayout(self.layout)

        # Connect to data store signal
        self.data_store.counter_updated.connect(self.update_label)

    def set_counter(self):
        try:
            value = int(self.input.text())
            self.data_store.set_counter(value)
        except ValueError:
            print("Invalid input: Enter a number")

    def update_label(self, value):
        self.label.setText(f"Counter: {value}")