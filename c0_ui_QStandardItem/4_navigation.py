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

        # Top-level item:
        page1 = QStandardItem("1. Page 1")
        page1.appendRow([QStandardItem("1.1 Child A")])
        page1.appendRow([QStandardItem("1.2 Child B")])

        # Top-level item:
        page2 = QStandardItem("2. Page 2")
        page2.appendRow([QStandardItem("2.1 Child C")])

        # Add top-level items to model
        model.appendRow([page1])
        model.appendRow([page2])


        # Tree view
        view = QTreeView()
        view.setHeaderHidden(True)
        view.setStyleSheet("QTreeWidget::item { height: 28px; }")
        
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
