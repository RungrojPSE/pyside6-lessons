import sys
import numpy as np
import fortran_lstsq

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QHBoxLayout,
    QPushButton, QTableWidget, QTableWidgetItem
)

import pyqtgraph as pg


class LeastSquaresApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Least Squares Interactive Demo")

        # -------------------------
        # Data containers
        # -------------------------
        self.x = None
        self.y = None
        self.y_fit = None

        # -------------------------
        # UI
        # -------------------------
        central = QWidget()
        main_layout = QVBoxLayout(central)

        # ---- Buttons ----
        btn_layout = QHBoxLayout()

        self.btn_random = QPushButton("Random Data")
        self.btn_fit = QPushButton("Fit Data")

        self.btn_random.clicked.connect(self.generate_random_data)
        self.btn_fit.clicked.connect(self.fit_data)

        btn_layout.addWidget(self.btn_random)
        btn_layout.addWidget(self.btn_fit)
        main_layout.addLayout(btn_layout)

        # ---- Table ----
        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels(["x", "y (data)", "y (fit)"])
        main_layout.addWidget(self.table)

        # ---- Plot ----
        self.plot = pg.PlotWidget(title="Least Squares Fit")
        self.plot.setLabel("left", "y")
        self.plot.setLabel("bottom", "x")
        self.plot.addLegend()

        # IMPORTANT: Disable auto-range (prevents runaway axes)
        self.plot.enableAutoRange(axis='xy', enable=False)

        self.scatter = self.plot.plot(
            pen=None,
            symbol="o",
            symbolSize=8,
            name="Data"
        )

        self.fit_line = self.plot.plot(
            pen=pg.mkPen(width=2),
            name="Fit"
        )

        main_layout.addWidget(self.plot)
        self.setCentralWidget(central)

        # Initialize
        self.generate_random_data()

    # -------------------------------------------------
    # Data generation
    # -------------------------------------------------
    def generate_random_data(self):
        np.random.seed(None)

        n = 20
        self.x = np.linspace(0, 10, n)

        true_a, true_b = 2.5, 1.0
        noise = np.random.normal(scale=2.0, size=n)

        self.y = true_a * self.x + true_b + noise
        self.y_fit = np.full_like(self.y, np.nan)

        self.update_table()
        self.update_plot(fitted=False)

    # -------------------------------------------------
    # Least squares fit
    # -------------------------------------------------
    def fit_data(self):
        if self.x is None or self.y is None:
            return

        A = np.column_stack([self.x, np.ones(len(self.x))])

        # Ensure Fortran-contiguous arrays
        A_fortran = np.asfortranarray(A)
        b_fortran = np.asfortranarray(self.y)

        # Call Fortran solver
        coeffs = fortran_lstsq.solve_lstsq(A_fortran, b_fortran)
        a, b = coeffs

        self.y_fit = a * self.x + b

        self.update_table()
        self.update_plot(fitted=True)

    # -------------------------------------------------
    # UI updates
    # -------------------------------------------------
    def update_table(self):
        self.table.setRowCount(len(self.x))

        for i in range(len(self.x)):
            self.table.setItem(i, 0, QTableWidgetItem(f"{self.x[i]:.3f}"))
            self.table.setItem(i, 1, QTableWidgetItem(f"{self.y[i]:.3f}"))

            fit_text = "" if np.isnan(self.y_fit[i]) else f"{self.y_fit[i]:.3f}"
            self.table.setItem(i, 2, QTableWidgetItem(fit_text))

    def update_plot(self, fitted=False):
        # Scatter data
        self.scatter.setData(self.x, self.y)

        # Fit line (never use clear())
        if fitted:
            self.fit_line.setData(self.x, self.y_fit)
            y_all = np.concatenate([self.y, self.y_fit])
        else:
            self.fit_line.setData([], [])
            y_all = self.y

        # Manual axis control
        xmin, xmax = self.x.min(), self.x.max()
        ymin, ymax = y_all.min(), y_all.max()

        self.plot.setXRange(xmin, xmax, padding=0.05)
        self.plot.setYRange(ymin, ymax, padding=0.1)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = LeastSquaresApp()
    win.resize(900, 600)
    win.show()
    sys.exit(app.exec())
