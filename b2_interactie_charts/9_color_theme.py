import sys
import pyqtgraph as pg
import numpy as np
from PySide6.QtWidgets import QApplication, QMainWindow, QToolBar, QLabel
from PySide6.QtGui import QAction, QPalette, QColor
from PySide6.QtCore import Qt

# 1. THEME DATA OBJECT
# Define colors for Light and Dark modes in one place
THEMES = {
    "light": {
        "ui_window": "#f0f0f0",      # Color for Main Window background
        "ui_text": "#000000",        # Color for UI Text
        "ui_base": "#ffffff",        # Color for input fields/widget backgrounds
        "pg_background": "w",        # PyQtGraph background (w = white)
        "pg_foreground": "k",        # PyQtGraph axis/text (k = black)
        "plot_pen": "#0000FF"        # Default line color (Blue)
    },
    "dark": {
        "ui_window": "#2b2b2b",      # Dark Gray
        "ui_text": "#ffffff",        # White
        "ui_base": "#1e1e1e",        # Darker Gray
        "pg_background": "#1e1e1e",  # Match ui_base
        "pg_foreground": "#d0d0d0",  # Light Gray for axis
        "plot_pen": "#00FFFF"        # Default line color (Cyan for contrast)
    }
}

pg.setConfigOption('antialias', True)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Themed Plotter")
        self.resize(900, 600)
        
        # State to track current graph data
        self.current_plot_type = "sine" 
        self.current_theme = "light"

        # --- Setup UI ---
        self.plot_widget = pg.PlotWidget(title="Interactive Plot")
        self.setCentralWidget(self.plot_widget)
        self.plot_widget.showGrid(x=True, y=True, alpha=0.3)

        # --- Setup Toolbar ---
        toolbar = QToolBar("Main Toolbar")
        self.addToolBar(toolbar)

        # Plot Actions
        self.act_sine = QAction("Sine", self)
        self.act_sine.triggered.connect(lambda: self.update_plot("sine"))
        toolbar.addAction(self.act_sine)

        self.act_cosine = QAction("Cosine", self)
        self.act_cosine.triggered.connect(lambda: self.update_plot("cosine"))
        toolbar.addAction(self.act_cosine)

        toolbar.addSeparator()

        # Theme Toggle Action
        self.act_theme = QAction("Switch to Dark Mode", self)
        self.act_theme.triggered.connect(self.toggle_theme)
        toolbar.addAction(self.act_theme)

        # --- Initial Setup ---
        self.apply_theme("light") # Apply default theme
        self.update_plot("sine")

    def toggle_theme(self):
        """Switches between light and dark themes."""
        if self.current_theme == "light":
            self.apply_theme("dark")
            self.act_theme.setText("Switch to Light Mode")
        else:
            self.apply_theme("light")
            self.act_theme.setText("Switch to Dark Mode")
        
        # Re-draw plot to apply new line colors (pen)
        self.update_plot(self.current_plot_type)

    def apply_theme(self, theme_name):
        """Applies the theme data object to both PySide6 UI and PyQtGraph."""
        self.current_theme = theme_name
        data = THEMES[theme_name]

        # 1. Apply to PySide6 UI (Standard Qt Widgets)
        palette = QPalette()
        palette.setColor(QPalette.Window, QColor(data["ui_window"]))
        palette.setColor(QPalette.WindowText, QColor(data["ui_text"]))
        palette.setColor(QPalette.Base, QColor(data["ui_base"]))
        palette.setColor(QPalette.Text, QColor(data["ui_text"]))
        palette.setColor(QPalette.Button, QColor(data["ui_window"]))
        palette.setColor(QPalette.ButtonText, QColor(data["ui_text"]))
        QApplication.instance().setPalette(palette)

        # 2. Apply to PyQtGraph (The Chart)
        # Set background
        self.plot_widget.setBackground(data["pg_background"])
        
        # Set Axis colors (Left, Bottom, Top, Right)
        # We need to change the 'pen' (line) and 'textPen' (numbers) of the axes
        items = [self.plot_widget.getPlotItem(), 
                 self.plot_widget.getPlotItem().getAxis('left'), 
                 self.plot_widget.getPlotItem().getAxis('bottom')]
        
        for item in items:
            if hasattr(item, 'setPen'):
                item.setPen(data["pg_foreground"])
            if hasattr(item, 'setTextPen'):
                item.setTextPen(data["pg_foreground"])

        # Update the Title color
        self.plot_widget.getPlotItem().setTitle(
            self.plot_widget.getPlotItem().titleLabel.text, 
            color=data["pg_foreground"]
        )

    def update_plot(self, plot_type):
        """Draws the data based on current plot type and current theme."""
        self.current_plot_type = plot_type
        self.plot_widget.clear()
        
        theme_data = THEMES[self.current_theme]
        
        # Create a pen based on the theme
        # We use a thicker width (2.0) for better visibility
        pen = pg.mkPen(color=theme_data["plot_pen"], width=2.0)

        if plot_type == "sine":
            self.plot_widget.setTitle("Sine Wave", color=theme_data["pg_foreground"])
            x = np.linspace(0, 4*np.pi, 1000)
            y = np.sin(x)
            self.plot_widget.plot(x, y, pen=pen)

        elif plot_type == "cosine":
            self.plot_widget.setTitle("Cosine Wave", color=theme_data["pg_foreground"])
            x = np.linspace(0, 4*np.pi, 1000)
            y = np.cos(x)
            self.plot_widget.plot(x, y, pen=pen)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # We must set a style that supports Palette modification well (like Fusion)
    app.setStyle("Fusion") 
    
    win = MainWindow()
    win.show()
    sys.exit(app.exec())