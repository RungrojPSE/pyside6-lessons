import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QFrame

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QFrame Example")

        # Create a frame
        frame = QFrame()
        frame.setFrameShape(QFrame.Panel)       # Box, Panel, HLine, VLine, etc.
        frame.setFrameShadow(QFrame.Plain)   # Raised, Sunken, Plain
        frame.setLineWidth(2)

        # Add a label inside the frame
        label = QLabel("This is inside a frame")
        layout_inside = QVBoxLayout()
        layout_inside.addWidget(label)
        frame.setLayout(layout_inside)

        # Main layout
        main_layout = QVBoxLayout()
        main_layout.addWidget(frame)
        self.setLayout(main_layout)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.resize(1260, 750)
    window.showMaximized()
    sys.exit(app.exec())
