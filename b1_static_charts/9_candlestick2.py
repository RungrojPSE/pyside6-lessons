import sys
import random
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCharts import (
    QChartView, QChart, QCandlestickSeries, QCandlestickSet
)
from PySide6.QtCore import Qt, QDateTime
from PySide6.QtGui import QPainter
from PySide6.QtCharts import QValueAxis, QDateTimeAxis

class CandlestickChartExample(QMainWindow):
    def __init__(self):
        super().__init__()

        # --- 1. Create a QCandlestickSeries ---
        series = QCandlestickSeries()
        series.setName("Random Stock Price")
        series.setIncreasingColor(Qt.green)
        series.setDecreasingColor(Qt.red)

        # --- 2. Generate random data and populate the series ---
        self.generate_random_data(series, 20)
        
        # --- 3. Create a QChart and add the series ---
        chart = QChart()
        chart.addSeries(series)
        chart.setTitle("Candlestick Chart with Random Data")
        chart.setAnimationOptions(QChart.SeriesAnimations)
        
        # --- 4. Configure the axes ---
        # Y-axis (Value Axis) for prices
        axisY = QValueAxis()
        axisY.setLabelFormat("$%.2f")
        axisY.setTitleText("Price ($)")
        axisY.setMin(0)
        axisY.setMax(120)
        chart.addAxis(axisY, Qt.AlignmentFlag.AlignLeft)
        series.attachAxis(axisY)
        
        # X-axis (DateTime Axis) for dates
        axisX = QDateTimeAxis()
        axisX.setFormat("MMM dd")
        axisX.setTitleText("Date")
        axisX.setTickCount(series.count() + 1)
        chart.addAxis(axisX, Qt.AlignmentFlag.AlignBottom)
        series.attachAxis(axisX)

        # --- 5. Create a QChartView to display the chart ---
        chartView = QChartView(chart)
        chartView.setRenderHint(QPainter.Antialiasing)
        self.setCentralWidget(chartView)
        self.setWindowTitle("PySide6 Qt Charts Candlestick")
        self.resize(1000, 600)

    def generate_random_data(self, series, count):
        """Generates random OHLC data and adds it to the series."""
        start_date_str = "2025-01-01"
        current_date_obj = QDateTime.fromString(start_date_str, "yyyy-MM-dd")
        current_price = 50.0

        for i in range(count):
            open_price = current_price
            
            # Simulate daily price change
            change = random.uniform(-5.0, 5.0)
            close_price = max(1.0, open_price + change)
            
            # Determine high and low
            high_price = max(open_price, close_price) + random.uniform(1.0, 5.0)
            low_price = min(open_price, close_price) - random.uniform(1.0, 5.0)

            # Ensure high is >= low and all values are positive
            high_price = max(high_price, low_price)
            low_price = min(high_price, low_price)
            open_price = max(1.0, open_price)
            close_price = max(1.0, close_price)
            high_price = max(1.0, high_price)
            low_price = max(1.0, low_price)
            
            candlestick_set = QCandlestickSet(
                open_price, high_price, low_price, close_price, current_date_obj.toMSecsSinceEpoch()
            )
            
            series.append(candlestick_set)
            
            # Update price and date for the next day
            current_price = close_price
            current_date_obj = current_date_obj.addDays(1)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CandlestickChartExample()
    window.show()
    sys.exit(app.exec())