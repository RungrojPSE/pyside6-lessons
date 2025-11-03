
import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCharts import QChart, QChartView
from PySide6.QtGui import QPainter
from PySide6.QtCore import Qt

from PySide6.QtCharts import QBarSet, QBarSeries, QBarCategoryAxis

app = QApplication(sys.argv)

set0 = QBarSet("Jane")
set1 = QBarSet("John")
set0 << 1 << 2 << 3 << 4 << 5
set1 << 5 << 0 << 0 << 4 << 0

series = QBarSeries()
series.append(set0)
series.append(set1)

chart = QChart()
chart.addSeries(series)
chart.setTitle("Bar Chart Example")

categories = ["Mon", "Tue", "Wed", "Thu", "Fri"]
axisX = QBarCategoryAxis()
axisX.append(categories)
chart.addAxis(axisX, Qt.AlignBottom)
series.attachAxis(axisX)

chart.createDefaultAxes()

view = QChartView(chart)
view.setRenderHint(QPainter.Antialiasing)

window = QMainWindow()
window.setCentralWidget(view)
window.resize(600, 400)
window.show()
sys.exit(app.exec())
