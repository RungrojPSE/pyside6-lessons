import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCharts import (
    QChartView, QChart, QBoxPlotSeries, QBoxSet
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPainter
from PySide6.QtCharts import QValueAxis, QBarCategoryAxis

class BoxPlotChartExample(QMainWindow):
    def __init__(self):
        super().__init__()

        # --- 1. Create a QBoxPlotSeries ---
        series = QBoxPlotSeries()
        series.setName("Data Samples")

        # --- 2. Create and Populate QBoxSet for Sample 1 ---
        # The values must be in the order: minimum, Q1, median, Q3, maximum
        boxSet1 = QBoxSet("Sample 1")
        boxSet1 << 5.0 << 6.5 << 8.0 << 9.0 << 12.0
        
        # --- 3. Create and Populate QBoxSet for Sample 2 ---
        boxSet2 = QBoxSet("Sample 2")
        boxSet2 << 3.0 << 5.0 << 7.0 << 8.5 << 10.0
        
        # --- 4. Add the box sets to the series ---
        series.append(boxSet1)
        series.append(boxSet2)
        
        # --- 5. Create a QChart and add the series ---
        chart = QChart()
        chart.addSeries(series)
        chart.setTitle("Box Plot Chart Example")
        chart.setAnimationOptions(QChart.SeriesAnimations)
        
        # --- 6. Configure the axes ---
        # Y-axis (Value Axis)
        axisY = QValueAxis()
        axisY.setTickCount(11)
        axisY.setLabelFormat("%.1f")
        axisY.setTitleText("Values")
        chart.addAxis(axisY, Qt.AlignmentFlag.AlignLeft)
        series.attachAxis(axisY)
        
        # X-axis (Category Axis)
        categories = ["Sample 1", "Sample 2"]
        axisX = QBarCategoryAxis()
        axisX.append(categories)
        axisX.setTitleText("Categories")
        chart.addAxis(axisX, Qt.AlignmentFlag.AlignBottom)
        series.attachAxis(axisX)

        # --- 7. Create a QChartView to display the chart ---
        chartView = QChartView(chart)
        chartView.setRenderHint(QPainter.Antialiasing)
        self.setCentralWidget(chartView)
        self.setWindowTitle("PySide6 Qt Charts Box Plot")
        self.resize(800, 600)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BoxPlotChartExample()
    window.resize(600, 400)
    window.show()
    sys.exit(app.exec())
    