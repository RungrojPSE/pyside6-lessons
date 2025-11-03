
import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCharts import QChart, QChartView
from PySide6.QtGui import QPainter

from PySide6.QtCharts import QCandlestickSeries, QCandlestickSet

app = QApplication(sys.argv)

series = QCandlestickSeries()
series.setName("Stock Data")
series.setIncreasingColor("green")
series.setDecreasingColor("red")

series.append(QCandlestickSet(210, 215, 200, 205))  # open, high, low, close
series.append(QCandlestickSet(205, 220, 200, 215))
series.append(QCandlestickSet(215, 225, 210, 220))

chart = QChart()
chart.addSeries(series)
chart.setTitle("Candlestick Chart")
chart.createDefaultAxes()

view = QChartView(chart)
view.setRenderHint(QPainter.Antialiasing)

window = QMainWindow()
window.setCentralWidget(view)
window.resize(600, 400)
window.show()
sys.exit(app.exec())
