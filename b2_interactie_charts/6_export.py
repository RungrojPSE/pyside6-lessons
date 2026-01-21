import sys
import pyqtgraph as pg
import pyqtgraph.exporters as exporters
from PySide6.QtWidgets import QApplication
import numpy as np

pg.setConfigOption('background', 'w')
pg.setConfigOption('foreground', 'k')
pg.setConfigOption('antialias', True)

app = QApplication(sys.argv)
win = pg.plot(title="Interactive Plot")

win.showGrid(x=True, y=True, alpha=0.1)

pen = pg.mkPen(color='b', width=1.5)

x = np.cos(np.linspace(0, 2*np.pi, 1000))
y = np.sin(np.linspace(0, 4*np.pi, 1000))
win.plot(x, y, pen=pen)

# ---- lebels ----
win.setLabel('left', 'x')
win.setLabel('bottom', 'y')
win.setTitle('Test Chart')

# ---- Box on all sides ----
plot_item = win.getPlotItem()
plot_item.showAxis('top')
plot_item.showAxis('right')

for ax in ['top', 'right', 'bottom', 'left']:
    plot_item.getAxis(ax).setPen(pg.mkPen('k', width=1))

# ---- Export ----
# exporter = exporters.ImageExporter(plot_item)
# exporter.parameters()['width'] = 1200
# exporter.export("figure.png")

exporter = exporters.SVGExporter(plot_item)
exporter.export("figure.svg")

sys.exit(app.exec())
