import sys
import pyqtgraph as pg
import numpy as np
from PySide6.QtWidgets import QApplication, QMainWindow, QToolBar
from PySide6.QtGui import QAction, QIcon

# Paper-style defaults (preserved from your code)
pg.setConfigOption('background', 'w')
pg.setConfigOption('foreground', 'k')
pg.setConfigOption('antialias', True)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Interactive Plot with Toolstrip")
        self.resize(800, 600)

        # 1. Create the PlotWidget (instead of pg.plot)
        self.plot_widget = pg.PlotWidget(title="Interactive Plot")
        self.setCentralWidget(self.plot_widget)

        # Apply grid settings
        self.plot_widget.showGrid(x=True, y=True, alpha=0.1)

        # 2. Create the Toolbar (Toolstrip)
        toolbar = QToolBar("Main Toolbar")
        self.addToolBar(toolbar)

        # 3. Add Actions (Buttons) to the Toolbar
        
        # Action for Sine Wave
        self.act_sine = QAction("Show Sine", self)
        self.act_sine.setStatusTip("Plot a Sine wave")
        self.act_sine.triggered.connect(self.plot_sine)
        toolbar.addAction(self.act_sine)

        # Action for Cosine Wave
        self.act_cosine = QAction("Show Cosine", self)
        self.act_cosine.setStatusTip("Plot a Cosine wave")
        self.act_cosine.triggered.connect(self.plot_cosine)
        toolbar.addAction(self.act_cosine)
        
        # Action for Random Noise
        self.act_random = QAction("Show Random", self)
        self.act_random.setStatusTip("Plot random noise")
        self.act_random.triggered.connect(self.plot_random)
        toolbar.addAction(self.act_random)

        # 4. Initialize with the default plot
        self.plot_sine()

    def plot_sine(self):
        """Clears the plot and draws a Sine wave."""
        self.plot_widget.clear() # Remove previous items
        self.plot_widget.setTitle("Sine Wave")
        
        x = np.linspace(0, 4*np.pi, 1000)
        y = np.sin(x)
        
        # Thicker blue line
        pen = pg.mkPen(color='b', width=1.5)
        self.plot_widget.plot(x, y, pen=pen)

    def plot_cosine(self):
        """Clears the plot and draws a Cosine wave."""
        self.plot_widget.clear()
        self.plot_widget.setTitle("Cosine Wave")
        
        x = np.linspace(0, 4*np.pi, 1000)
        y = np.cos(x)
        
        # Thicker red line
        pen = pg.mkPen(color='r', width=1.5)
        self.plot_widget.plot(x, y, pen=pen)

    def plot_random(self):
        """Clears the plot and draws random data."""
        self.plot_widget.clear()
        self.plot_widget.setTitle("Random Noise")
        
        x = np.linspace(0, 100, 1000)
        y = np.random.normal(size=1000)
        
        # Green line
        pen = pg.mkPen(color='g', width=1.0)
        self.plot_widget.plot(x, y, pen=pen)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())