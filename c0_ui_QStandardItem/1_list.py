import sys
from PySide6.QtWidgets import QApplication, QListView, QVBoxLayout, QWidget
from PySide6.QtGui import QStandardItemModel, QStandardItem

# Features of QStandardItem
# Each item can store:
# Text → QStandardItem("Hello")
# Icon → item.setIcon(QIcon("icon.png"))
# Check box → item.setCheckable(True)
# Editable field → default is editable; disable with item.setEditable(False)
# Custom data (store Python objects) →

# 🔹 Why use QStandardItemModel?
# ✅ More flexible than QTreeWidget, QTableWidget, etc.
# ✅ Works with all views (QListView, QTableView, QTreeView).
# ✅ Allows custom data roles (great for complex apps).
# ✅ Can be used with delegates for custom rendering.

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QStandardItemModel Example")

        # Model
        model = QStandardItemModel()

        # Add items
        model.appendRow(QStandardItem("Apple"))
        model.appendRow(QStandardItem("Banana"))
        model.appendRow(QStandardItem("Cherry"))

        # View
        view = QListView()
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
