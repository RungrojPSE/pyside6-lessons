import sys
from PySide6.QtWidgets import QApplication, QTableView, QVBoxLayout, QWidget
from PySide6.QtGui import QStandardItemModel, QStandardItem


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QStandardItemModel Example")

        model = QStandardItemModel(3, 2)  # 3 rows, 2 columns
        model.setHorizontalHeaderLabels(["Name", "Age"])

        # Fill cells
        model.setItem(0, 0, QStandardItem("Alice"))
        model.setItem(0, 1, QStandardItem("23"))
        model.setItem(1, 0, QStandardItem("Bob"))
        model.setItem(1, 1, QStandardItem("30"))

        view = QTableView()
        view.setModel(model)

        # Layout
        layout = QVBoxLayout()
        layout.addWidget(view)
        self.setLayout(layout)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
