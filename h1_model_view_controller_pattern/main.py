"""
The Model-View-Controller (MVC) pattern is one of the most widely used software architecture patterns,
especially in GUI applications and web frameworks. Its main benefit is separation of concerns, which makes your code easier to maintain, extend, and test.

Model
Handles data and business logic. It knows nothing about the user interface.

View
Handles presentation — what the user sees. It displays the model data but does not modify it directly.

Controller
Handles user input and interaction. It updates the model or view based on user actions.

1. Create view
2. Create model
3. Create controller
4. Create entry point
"""


# Model
class MainModel:
    def __init__(self):
        self._value = 0

    @property
    def value(self):
        return self._value

    def increment(self):
        self._value += 1

    def reset(self):
        self._value = 0


# View
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton

class MainView(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Counter")
        self.resize(1366, 768)
        
        # Widgets
        self.label = QLabel("0")
        self.label.setStyleSheet("font-size: 24px;")
        self.increment_btn = QPushButton("Increment")
        self.reset_btn = QPushButton("Reset")

        # Layout
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.increment_btn)
        layout.addWidget(self.reset_btn)
        self.setLayout(layout)

    def set_label(self, text: str):
        self.label.setText(text)


# Controller
class MainController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

        # Connect signals to slots
        self.view.increment_btn.clicked.connect(self.increment)
        self.view.reset_btn.clicked.connect(self.reset)

        # Initial update
        self.update_view()

    def increment(self):
        self.model.increment()
        self.update_view()

    def reset(self):
        self.model.reset()
        self.update_view()

    def update_view(self):
        self.view.set_label(str(self.model.value))




#  Entry point
import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QFont

def main():
    """Main application entry point"""
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 14))
    
    # Creaet and show main window
    model = MainModel()
    view = MainView()
    controller = MainController(model, view)
    
    view.showMaximized()
    # Start application event loop
    return app.exec()
    
if __name__ == "__main__":
    sys.exit(main())