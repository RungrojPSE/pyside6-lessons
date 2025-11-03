
# --- Program Entry Point ---
import sys
import time
from PySide6.QtWidgets import QApplication, QSplashScreen
from PySide6.QtGui import QFont, QIcon, QPixmap

import assets.resources
from views.qmainwindow_main import MainWindow
from models.main_model import MainModel
from controllers.main_ctrl import MainController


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
    time.sleep(1)
    
    # Set up MVP pattern
    model = MainModel()
    view = MainWindow()
    controller = MainController(model, view)
    
    view.setWindowIcon(QIcon(":/app-icons/assets/images/logo.ico"))
    view.show()
    splash.finish(view)
    return app.exec()

if __name__ == "__main__":
    sys.exit(main())
