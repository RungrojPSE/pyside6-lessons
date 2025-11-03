"""
1. splash logo
2. icons
3. built-in icons
4. images

Note:
    Use SVG whenever possible; the image will stay sharp when scaled.
    https://freesvgicons.com/search?q=open
    https://twemoji-cheatsheet.vercel.app/
    
Compile:
    pyside6-rcc assets/resources.qrc -o assets/resources.py
    
Let's check to compile into .exe
    pyinstaller --noconsole --icon=assets/images/logo.ico main.py
"""

# --- Views ---
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QToolBar, QWidget, QFormLayout,
    QTextEdit, QLabel, QVBoxLayout, QFrame
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QIcon, QAction, QPixmap

import assets.resources  # <-- important to register resources



class MainView(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Information")
        self.resize(800, 400)

        # --- Toolbar ---
        tool_bar = QToolBar("Main Toolbar", self)
        tool_bar.setMovable(False)
        # tool_bar.setToolButtonStyle(Qt.ToolButtonTextUnderIcon)
        tool_bar.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
        self.addToolBar(Qt.TopToolBarArea, tool_bar)
        
        # Toolbar actions with icons
        save_action = QAction(QIcon(":/ui-icons/assets/icons/save.svg"), "Save", self)
        open_action = QAction(QIcon(":/ui-icons/assets/icons/open.svg"), "Open", self)
        
        # Built-in icons
        btn1_action = QAction(QIcon.fromTheme("document-new"), "New", self)
        btn2_action = QAction(QIcon.fromTheme("document-open"), "Open", self)
        btn3_action = QAction(QIcon.fromTheme("document-save"), "Save", self)
        
        tool_bar.addAction(save_action)
        tool_bar.addAction(open_action)
        tool_bar.addAction(btn1_action)
        tool_bar.addAction(btn2_action)
        tool_bar.addAction(btn3_action)

        # --- Central widget layout ---
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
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
        any_text.setPlainText("Hello World")
        form.addRow("Any text:", any_text)
        layout.addLayout(form)

        # --- Embedded image ---
        image_label = QLabel()
        image_label.setAlignment(Qt.AlignCenter)
        image_label.setPixmap(QPixmap(":/images/assets/images/logo.png").scaled(100, 100, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        layout.addWidget(image_label)


# --- Entry Point ---
import sys
import time
from PySide6.QtWidgets import QApplication, QMainWindow, QSplashScreen
from PySide6.QtGui import QPixmap
import assets.resources

def main():
    """Main application entry point"""
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 14))
    
    # Load splash image
    # splash_pix = QPixmap("assets/images/logo.png")  # <-- use your logo image
    splash_pix = QPixmap(":/images/assets/images/logo.png")
    splash = QSplashScreen(splash_pix)
    splash.show()
    # Force GUI update so splash is visible immediately
    app.processEvents()
    # Simulate some heavy loading (e.g. imports, DB connection, etc.)
    time.sleep(2)
    
    view = MainView()
    view.setWindowIcon(QIcon(":/app-icons/assets/images/logo.ico"))
    view.show()
    splash.finish(view)
    return app.exec()

if __name__ == "__main__":
    sys.exit(main())


