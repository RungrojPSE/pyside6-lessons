import sys, random
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout
from PySide6.QtGui import QVector3D
from PySide6.QtDataVisualization import (
    Q3DScatter, QScatter3DSeries, QScatterDataProxy, QScatterDataItem, Q3DCamera
)

app = QApplication(sys.argv)

scatter = Q3DScatter()
container = QWidget.createWindowContainer(scatter)

proxy = QScatterDataProxy()
series = QScatter3DSeries(proxy)

points = []
for i in range(100):
    x = random.uniform(-5, 5)
    y = random.uniform(-5, 5)
    z = random.uniform(-5, 5)
    points.append(QScatterDataItem(QVector3D(x, y, z)))

proxy.resetArray(points)
scatter.addSeries(series)

# 🔹 Set to isometric view
scatter.scene().activeCamera().setCameraPreset(Q3DCamera.CameraPresetIsometricRightHigh)

layout = QVBoxLayout()
layout.addWidget(container)

window = QWidget()
window.setLayout(layout)
window.resize(800, 600)
window.show()

sys.exit(app.exec())
