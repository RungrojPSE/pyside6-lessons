"""
Configuration settings.
"""
import os
import sys

class Config:
    """Application configuration."""

    def __init__(self):
        self.mode = ""

        self.CALL_DIR = os.path.abspath(".")
        self.BUNDLE_DIR = os.path.dirname(__file__)
        self.EXE_DIR = os.path.dirname(sys.executable)
        
        # Detect running mode
        # "Development" -> run from Python
        # "Production" -> faster startup time, more size and files
        # "ProductionOnefile" slower startup time, better portable
        
        if hasattr(sys, "_MEIPASS"):
            self.mode = "ProductionOnefile"
            if os.path.basename(self.BUNDLE_DIR) == "_internal":
                self.mode = "Production"
        else:
            # Normal Python run
            self.mode = "Development"

        if self.mode == "ProductionOnefile":
            # pyinstaller --onefile --icon=logo.ico main.py
            self.DATABASE_PATH = os.path.join(self.EXE_DIR, "db", "db.db")
             
        elif self.mode == "Production":
            # pyinstaller --icon=logo.ico main.py
            # pyinstaller --noconfirm app.spec
            self.DATABASE_PATH = os.path.join(self.EXE_DIR, "db", "db.db")
            
        elif self.mode == "Development":
            # python C:\Users\groj\Desktop\pyside6_lessons\a1_pyinstaller\main.py
            self.DATABASE_PATH = os.path.join(self.BUNDLE_DIR, "dist", "db", "db.db")
        
# Global config instance
config = Config()

