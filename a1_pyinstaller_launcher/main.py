
# To test the different modes in config.py, run an application in these ways:

# 1. Development mode:
# - Run the script directly with Python:
#   ---
#   python main.py
#   ---
#   or call from other locations
#   ---
#   python c:\Users\groj\Desktop\pyside6_lessons\a1_pyinstaller\main.py
#   ---

# 2. Production mode (PyInstaller, folder output):
# - Build with:
#   ---
#   pyinstaller --icon=logo.ico main.py
#   ---
#   or run using app.spec will not create folder 'main'
#   ---
#   pyinstaller --noconfirm app.spec
# # python -m PyInstaller --clean --onefile --icon=logo.ico main.py
#   ---
# - Run the generated executable to see the location changes.

# 3. ProductionOnefile mode (PyInstaller, single file):
# - Build with:
#   ---
#   pyinstaller --onefile --icon=logo.ico main.py
#   ---
# - Run the generated executable to see the location changes.




# --- Views ---
from PySide6.QtWidgets import (
    QWidget, QFormLayout, QLineEdit, QPushButton, QComboBox, QTextEdit,
    QSpinBox, QDateEdit, QCheckBox, QHBoxLayout, QVBoxLayout,
    QLabel, QFrame, QApplication
)
from PySide6.QtCore import Qt, QDate
from PySide6.QtGui import QFont

from config import config


class MainView(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Information")
        self.resize(1200, 600)

        # Layout
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # Title
        title = QLabel("Information")
        title.setFont(QFont("Segoe UI", 18, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        # Separator
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)
        layout.addWidget(line)

        # Form layout
        form = QFormLayout()
        form.setLabelAlignment(Qt.AlignRight)
        form.setFormAlignment(Qt.AlignHCenter)
        form.setVerticalSpacing(12)

        any_text = QTextEdit()
        text = f"mode: {config.mode}\n"
        text += f"call_dir: {config.CALL_DIR}\n"
        text += f"bundle_dir: {config.BUNDLE_DIR}\n"
        text += f"exe_dir: {config.EXE_DIR}\n"
        text += f"db_file: {config.DATABASE_PATH}\n"

        any_text.setPlainText(text)
        
        form.addRow("Any text:", any_text)

        layout.addLayout(form)


# --- Entry Point ---
import sys

def main():
    """Main application entry point"""
    
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 18))

    view = MainView()

    view.show()
    return app.exec()

if __name__ == "__main__":
    sys.exit(main())


