import sys
from PySide6.QtWidgets import QApplication, QTreeView, QVBoxLayout, QWidget
from PySide6.QtGui import QStandardItemModel, QStandardItem
from PySide6.QtGui import QFont

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QStandardItemModel Example")

        # Create model with headers
        model = QStandardItemModel()
        model.setHorizontalHeaderLabels(["Category", "Description"])

        # Top-level item: Fruits
        fruits = QStandardItem("Fruits")
        fruits.appendRow([QStandardItem("Apple"), QStandardItem("Red or green")])
        fruits.appendRow([QStandardItem("Banana"), QStandardItem("Yellow")])

        # Top-level item: Vegetables
        veggies = QStandardItem("Vegetables")
        veggies.appendRow([QStandardItem("Carrot"), QStandardItem("Orange")])

        # Add top-level items to model
        model.appendRow([fruits, QStandardItem("Category of fruits")])
        model.appendRow([veggies, QStandardItem("Category of veggies")])

        # Tree view
        view = QTreeView()
        view.setModel(model)
        view.expandAll()

        # Layout
        layout = QVBoxLayout()
        layout.addWidget(view)
        self.setLayout(layout)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 14))
    window = MainWindow()
    window.resize(1260, 750)
    window.show()
    sys.exit(app.exec())
