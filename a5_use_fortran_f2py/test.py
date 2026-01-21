import sys
import numpy as np

import pyqtgraph as pg
pg.setConfigOptions(useOpenGL=False)

from PySide6.QtWidgets import QApplication

app = QApplication(sys.argv)

w = pg.PlotWidget(title="Test Plot")
w.enableAutoRange(False)
w.setXRange(0, 10)
w.setYRange(0, 25)
w.showGrid(x=True, y=True)

x = np.linspace(0, 10, 20)
y = 2 * x + 1

# ---- Scatter ----
scatter = w.plot(
    x, y,
    pen=None,
    symbol='o',
    symbolSize=8,
    symbolBrush='r',
    name="Data"
)

# ---- Line (EXPLICIT COLOR!) ----
line = w.plot(
    x, y,
    pen=pg.mkPen(color='y', width=2),
    name="Fit"
)

w.resize(600, 400)
w.show()

sys.exit(app.exec())
