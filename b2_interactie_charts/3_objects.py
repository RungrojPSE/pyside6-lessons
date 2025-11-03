# pip install pyqtgraph

import sys
import numpy as np
import pyqtgraph as pg
from pyqtgraph.Qt import QtWidgets

app = QtWidgets.QApplication(sys.argv)

w = pg.GraphicsLayoutWidget(show=True)
w.setWindowTitle('Graph Example')

view = w.addViewBox()
view.setAspectLocked()

# Create random node positions
pos = np.array([
    [0, 0],
    [1, 0],
    [0.5, 1],
    [1.5, 1]
], dtype=float)

# Define edges as pairs of node indices
adj = np.array([
    [0, 1],
    [1, 2],
    [0, 2],
    [1, 3]
])

# Optional: Node symbols and sizes
symbols = ['o', 'o', 't', 's']   # circle, triangle, square
sizes = [20, 30, 40, 50]

graph = pg.GraphItem()
graph.setData(
    pos=pos,
    adj=adj,
    size=sizes,
    symbol=symbols,
    pxMode=True
)

view.addItem(graph)

sys.exit(app.exec())
