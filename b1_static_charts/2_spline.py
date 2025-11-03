
import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCharts import QChart, QChartView
from PySide6.QtGui import QPainter

from PySide6.QtCharts import QSplineSeries

app = QApplication(sys.argv)
series = QSplineSeries()
series.append(0, 5)
series.append(2, 3)
series.append(3, 6)
series.append(7, 2)

chart = QChart()
chart.addSeries(series)
chart.setTitle("Spline Chart")
chart.createDefaultAxes()

view = QChartView(chart)
view.setRenderHint(QPainter.Antialiasing)

window = QMainWindow()
window.setCentralWidget(view)
window.resize(600, 400)
window.show()
sys.exit(app.exec())
