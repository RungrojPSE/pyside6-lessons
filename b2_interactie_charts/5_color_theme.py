import sys
import pyqtgraph as pg
from PySide6.QtWidgets import QApplication
import numpy as np

# Paper-style defaults
pg.setConfigOption('background', 'w')
pg.setConfigOption('foreground', 'k')
pg.setConfigOption('antialias', True)

app = QApplication(sys.argv)
win = pg.plot(title="Interactive Plot")

# Light gray grid
win.showGrid(x=True, y=True, alpha=0.1)

# Thicker line for publication
pen = pg.mkPen(color='b', width=1.5)
x = np.cos(np.linspace(0, 2*np.pi, 1000))
y = np.sin(np.linspace(0, 4*np.pi, 1000))
win.plot(x, y, pen=pen)

# Improve axis appearance
plot_item = win.getPlotItem()

sys.exit(app.exec())

