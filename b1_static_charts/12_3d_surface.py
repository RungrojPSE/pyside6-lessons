import sys, math
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout
from PySide6.QtGui import QVector3D
from PySide6.QtDataVisualization import Q3DSurface, QSurface3DSeries, QSurfaceDataProxy, QSurfaceDataItem

app = QApplication(sys.argv)

surface = Q3DSurface()
container = QWidget.createWindowContainer(surface)

proxy = QSurfaceDataProxy()
series = QSurface3DSeries(proxy)

# Build data: each row is a list of QSurfaceDataItem
rows = []
for x in range(30):
    row = []
    for y in range(30):
        z = math.sin(x * 0.2) * math.cos(y * 0.2)  # sample function
        row.append(QSurfaceDataItem(QVector3D(x, z, y)))
    rows.append(row)

proxy.resetArray(rows)
surface.addSeries(series)

layout = QVBoxLayout()
layout.addWidget(container)

window = QWidget()
window.setLayout(layout)
window.resize(800, 600)
window.show()

sys.exit(app.exec())
