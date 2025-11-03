
import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCharts import QChart, QChartView
from PySide6.QtGui import QPainter

from PySide6.QtCharts import QLineSeries, QAreaSeries

app = QApplication(sys.argv)
upper = QLineSeries()
upper.append(0, 6)
upper.append(3, 4)
upper.append(7, 6)

lower = QLineSeries()
lower.append(0, 2)
lower.append(3, 2)
lower.append(7, 2)

series = QAreaSeries(upper, lower)

chart = QChart()
chart.addSeries(series)
chart.setTitle("Area Chart")
chart.createDefaultAxes()

view = QChartView(chart)
view.setRenderHint(QPainter.Antialiasing)

window = QMainWindow()
window.setCentralWidget(view)
window.resize(600, 400)
window.show()
sys.exit(app.exec())
