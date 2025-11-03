
import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCharts import QChart, QChartView
from PySide6.QtGui import QPainter

from PySide6.QtCharts import QPolarChart, QLineSeries, QValueAxis

app = QApplication(sys.argv)

series = QLineSeries()
series.append(0, 3)
series.append(45, 2)
series.append(90, 5)
series.append(180, 4)
series.append(270, 3)
series.append(360, 3)

chart = QPolarChart()
chart.addSeries(series)
chart.setTitle("Polar Line Chart")

axisAngular = QValueAxis()
axisAngular.setTickCount(9)
axisAngular.setLabelFormat("%d")
axisAngular.setRange(0, 360)
chart.addAxis(axisAngular, QPolarChart.PolarOrientationAngular)
series.attachAxis(axisAngular)

axisRadial = QValueAxis()
axisRadial.setRange(0, 5)
chart.addAxis(axisRadial, QPolarChart.PolarOrientationRadial)
series.attachAxis(axisRadial)

view = QChartView(chart)
view.setRenderHint(QPainter.Antialiasing)

window = QMainWindow()
window.setCentralWidget(view)
window.resize(600, 400)
window.show()
sys.exit(app.exec())
