#Run python 1_line.py

import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCharts import QChart, QChartView
from PySide6.QtGui import QPainter


from PySide6.QtCharts import QLineSeries

app = QApplication(sys.argv)
series = QLineSeries()
series.append(0, 6)
series.append(2, 4)
series.append(3, 8)
series.append(7, 4)

chart = QChart()
chart.addSeries(series)
chart.setTitle("Line Chart")
chart.createDefaultAxes()

view = QChartView(chart)
view.setRenderHint(QPainter.Antialiasing)

window = QMainWindow()
window.setCentralWidget(view)
window.resize(600, 400)
window.show()
sys.exit(app.exec())
