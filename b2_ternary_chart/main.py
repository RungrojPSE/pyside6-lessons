import sys
import numpy as np
import pyqtgraph as pg
from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QFont

pg.setConfigOptions(antialias=True)

# -----------------------------
# Ternary to Cartesian
# -----------------------------
def ternary_to_xy(a, b, c):
    s = a + b + c
    a, b, c = a / s, b / s, c / s

    x = b + 0.5 * c
    y = (np.sqrt(3) / 2) * c
    return x, y


# -----------------------------
# Draw ternary grid lines
# -----------------------------
def draw_grid(plot, step=0.1):
    pen = pg.mkPen((180, 180, 180), width=1, style=pg.QtCore.Qt.DashLine)

    vals = np.arange(step, 1, step)

    for v in vals:
        # A = const
        p1 = ternary_to_xy(v, 0, 1 - v)
        p2 = ternary_to_xy(v, 1 - v, 0)
        plot.plot([p1[0], p2[0]], [p1[1], p2[1]], pen=pen)

        # B = const
        p1 = ternary_to_xy(0, v, 1 - v)
        p2 = ternary_to_xy(1 - v, v, 0)
        plot.plot([p1[0], p2[0]], [p1[1], p2[1]], pen=pen)

        # C = const
        p1 = ternary_to_xy(0, 1 - v, v)
        p2 = ternary_to_xy(1 - v, 0, v)
        plot.plot([p1[0], p2[0]], [p1[1], p2[1]], pen=pen)


# -----------------------------
# Main application
# -----------------------------
app = QApplication(sys.argv)

plot = pg.PlotWidget()
plot.setWindowTitle("Ternary Diagram (pyqtgraph)")
plot.setAspectLocked(True)
plot.hideAxis('bottom')
plot.hideAxis('left')
plot.setBackground("w")

# -----------------------------
# Draw outer triangle
# -----------------------------
A = ternary_to_xy(1, 0, 0)
B = ternary_to_xy(0, 1, 0)
C = ternary_to_xy(0, 0, 1)

x_tri = [A[0], B[0], C[0], A[0]]
y_tri = [A[1], B[1], C[1], A[1]]

plot.plot(x_tri, y_tri, pen=pg.mkPen('k', width=2))

# -----------------------------
# Grid lines
# -----------------------------
draw_grid(plot, step=0.1)

# -----------------------------
# Axis labels
# -----------------------------
font = QFont()
font.setPointSize(12)

labelA = pg.TextItem("A", color='k', anchor=(0.5, 1.2))
labelA.setFont(font)
labelA.setPos(A[0], A[1])
plot.addItem(labelA, ignoreBounds=True)

labelB = pg.TextItem("B", color='k', anchor=(0.5, -0.2))
labelB.setFont(font)
labelB.setPos(B[0], B[1])
plot.addItem(labelB, ignoreBounds=True)

labelC = pg.TextItem("C", color='k', anchor=(0.5, -0.2))
labelC.setFont(font)
labelC.setPos(C[0], C[1])
plot.addItem(labelC, ignoreBounds=True)

# -----------------------------
# Sample ternary data
# -----------------------------
data = np.array([
    [0.2, 0.5, 0.3],
    [0.1, 0.1, 0.8],
    [0.4, 0.4, 0.2],
    [0.6, 0.2, 0.2],
])

xs, ys = [], []
for a, b, c in data:
    x, y = ternary_to_xy(a, b, c)
    xs.append(x)
    ys.append(y)

scatter = pg.ScatterPlotItem(
    xs, ys,
    size=12,
    brush=pg.mkBrush(255, 0, 0, 180),
    pen=pg.mkPen('k')
)

plot.addItem(scatter)

# -----------------------------
# Final layout
# -----------------------------
plot.setXRange(-0.05, 1.05)
plot.setYRange(-0.05, np.sqrt(3)/2 + 0.05)

plot.show()
sys.exit(app.exec())
