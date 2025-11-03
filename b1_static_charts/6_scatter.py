
import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCharts import QChart, QChartView
from PySide6.QtGui import QPainter

from PySide6.QtCharts import QScatterSeries

app = QApplication(sys.argv)
series = QScatterSeries()
series.append(1, 1)
series.append(2, 3)
series.append(3, 2)
series.append(4, 5)

chart = QChart()
chart.addSeries(series)
chart.setTitle("Scatter Chart")
chart.createDefaultAxes()

view = QChartView(chart)
view.setRenderHint(QPainter.Antialiasing)

window = QMainWindow()
window.setCentralWidget(view)
window.resize(600, 400)
window.show()
sys.exit(app.exec())
