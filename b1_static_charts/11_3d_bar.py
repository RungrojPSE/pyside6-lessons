import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout
from PySide6.QtDataVisualization import Q3DBars, QBar3DSeries, QBarDataItem

app = QApplication(sys.argv)

bars = Q3DBars()
container = QWidget.createWindowContainer(bars)

series = QBar3DSeries()

# Data as list of lists
data = [
    [QBarDataItem(1.0), QBarDataItem(2.0), QBarDataItem(3.0)],
    [QBarDataItem(2.0), QBarDataItem(4.0), QBarDataItem(6.0)],
]

series.dataProxy().resetArray(data)
bars.addSeries(series)

layout = QVBoxLayout()
layout.addWidget(container)

window = QWidget()
window.setLayout(layout)
window.resize(600, 400)
window.show()

sys.exit(app.exec())
