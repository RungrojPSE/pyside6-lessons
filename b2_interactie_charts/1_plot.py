# pip install pyqtgraph
# Scientific Graphics from PyQtGraph
# https://www.pyqtgraph.org/

import sys
import pyqtgraph as pg
from PySide6.QtWidgets import QApplication
import numpy as np

# Interactive Plot, zoom all, zoom x-axis, zoom y-axis, pan,
app = QApplication(sys.argv)
win = pg.plot(title="Interactive Plot")
win.plot([1,3,2,4,6,5])
sys.exit(app.exec())
