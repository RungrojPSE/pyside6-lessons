
import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCharts import QChart, QChartView
from PySide6.QtGui import QPainter

from PySide6.QtCharts import QPieSeries

app = QApplication(sys.argv)

series = QPieSeries()
series.append("Apples", 30)
series.append("Bananas", 20)
series.append("Cherries", 50)

# Make it a donut
series.setHoleSize(0.35)

chart = QChart()
chart.addSeries(series)
chart.setTitle("Pie / Donut Chart")

view = QChartView(chart)
view.setRenderHint(QPainter.Antialiasing)

window = QMainWindow()
window.setCentralWidget(view)
window.resize(600, 400)
window.show()
sys.exit(app.exec())