import sys
from PySide6.QtWidgets import QApplication, QTreeWidget, QTreeWidgetItem, QWidget, QVBoxLayout


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QTreeWidget Example")

        # Tree widget with 2 columns
        self.tree = QTreeWidget()
        self.tree.setColumnCount(2)
        self.tree.setHeaderLabels(["Name", "Description"])

        # Add top-level item
        parent = QTreeWidgetItem(["Fruits", "Category of fruits"])
        self.tree.addTopLevelItem(parent)

        # Add children under "Fruits"
        child1 = QTreeWidgetItem(["Apple", "Red or green"])
        child2 = QTreeWidgetItem(["Banana", "Yellow"])
        parent.addChildren([child1, child2])

        # Expand by default
        self.tree.expandAll()

        # Layout
        layout = QVBoxLayout()
        layout.addWidget(self.tree)
        self.setLayout(layout)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.resize(400, 300)
    window.showMaximized()
    sys.exit(app.exec())
