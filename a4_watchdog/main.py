"""
Stay hot reload the view with watchdog package

Run:
python watcher.py

# Change the view in watcher.py to develop the view
"""

import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem,
    QTabWidget, QTextEdit, QFrame, QMenuBar, QMenu,
    QStatusBar, QToolBar, QLabel
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QIcon, QAction


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mini App Demo")

        # ---------------- MenuBar ----------------
        # menu_bar = self.menuBar()
        # file_menu = menu_bar.addMenu("&File")
        # edit_menu = menu_bar.addMenu("&Edit")
        # view_menu = menu_bar.addMenu("&View")

        # new_action = QAction("New File", self)
        # exit_action = QAction("Exit", self)
        # exit_action.triggered.connect(self.close)
        # file_menu.addAction(new_action)
        # file_menu.addSeparator()
        # file_menu.addAction(exit_action)

        # ---------------- ToolBar ----------------
        tool_bar = QToolBar("Main Toolbar")
        tool_bar.setMovable(False)
        self.addToolBar(Qt.TopToolBarArea, tool_bar)

        run_action = QAction(QIcon(), "Run", self)
        save_action = QAction(QIcon(), "Save", self)
        tool_bar.addAction(run_action)
        tool_bar.addAction(save_action)

        # ---------------- Explorer (Tree) ----------------
        self.tree = QTreeWidget()
        self.tree.setHeaderHidden(True)
        self.tree.setStyleSheet("QTreeWidget::item { height: 28px; }")

        root1 = QTreeWidgetItem(["1. Page 1"])
        root2 = QTreeWidgetItem(["2. Page 2"])
        child11 = QTreeWidgetItem(["1.1 Child Page 1"])
        root1.addChild(child11)

        self.tree.addTopLevelItem(root1)
        self.tree.addTopLevelItem(root2)
        self.tree.expandAll()

        # ---------------- Editor Tabs ----------------
        self.tabs = QTabWidget()
        editor1 = QTextEdit()
        editor1.setPlainText("// Welcome to Mini VSCode\n")
        editor2 = QTextEdit()
        editor2.setPlainText("// Another file here\n")

        self.tabs.addTab(editor1, "main.py")
        self.tabs.addTab(editor2, "readme.md")

        # ---------------- Log ----------------
        self.terminal = QTextEdit()
        self.terminal.setReadOnly(True)
        self.terminal.setPlainText("Terminal started...\n")

        # ---------------- Splitters ----------------
        splitter2 = QSplitter(Qt.Vertical)  # editor + terminal
        splitter2.addWidget(self.tabs)
        splitter2.addWidget(self.terminal)
        splitter2.setSizes([400, 150])

        splitter1 = QSplitter(Qt.Horizontal)  # explorer + right side
        splitter1.addWidget(self.tree)
        splitter1.addWidget(splitter2)
        splitter1.setSizes([200, 600])

        # ---------------- Central Widget ----------------
        central_widget = QWidget()
        layout = QVBoxLayout(central_widget)
        layout.addWidget(splitter1)
        self.setCentralWidget(central_widget)

        # ---------------- Status Bar ----------------
        # status = QStatusBar()
        # status.showMessage("Ready")
        # self.setStatusBar(status)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 14))

    window = MainWindow()
    window.resize(800, 500)
    window.show()

    sys.exit(app.exec())
