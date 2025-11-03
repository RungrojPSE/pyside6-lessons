import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QSplitter, QPushButton, QMdiArea, QMdiSubWindow, QTextEdit, QTabBar
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QIcon, QAction

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MDI Tab in Splitter")
        self.resize(1260, 750)

        # --- Sidebar ---
        sidebar_widget = QWidget()
        sidebar_layout = QVBoxLayout(sidebar_widget)

        add_button = QPushButton("Add Tab")
        add_button.clicked.connect(self.add_subwindow)
        sidebar_layout.addWidget(add_button)

        close_button = QPushButton("Close All Tabs")
        close_button.clicked.connect(self.close_all_tabs)
        sidebar_layout.addWidget(close_button)

        sidebar_layout.addStretch()

        # --- MDI Area ---
        self.mdi_area = QMdiArea()
        self.mdi_area.setViewMode(QMdiArea.TabbedView)  # Tabbed interface
        self.mdi_area.setTabsClosable(True)
        self.mdi_area.setTabsMovable(True)
        
        # Make tab bar more compact by finding and configuring the QTabBar
        # We'll call this after adding the first subwindow

        # --- Splitter ---
        splitter = QSplitter(Qt.Horizontal)
        splitter.addWidget(sidebar_widget)  # Left panel
        splitter.addWidget(self.mdi_area)   # Right panel (MDI)
        splitter.setSizes([150, 1100])

        # --- Main Layout ---
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.addWidget(splitter)
        self.setCentralWidget(container)

    def setup_compact_tabs(self):
        """Configure the tab bar to be more compact"""
        # Find the QTabBar within the MDI area
        tab_bar = self.mdi_area.findChild(QTabBar)
        if tab_bar:
            tab_bar.setExpanding(False)  # Make tabs compact, not expanding to fill space
            tab_bar.setUsesScrollButtons(True)  # Enable scroll buttons when many tabs

    def close_all_tabs(self):
        # Close each tab individually and force deletion
        for sub in self.mdi_area.subWindowList():
            sub.setAttribute(Qt.WA_DeleteOnClose)  # Ensure deletion
            sub.close()
            
    def add_subwindow(self):
        sub = QMdiSubWindow()
        sub.setAttribute(Qt.WA_DeleteOnClose)
        text_edit = QWidget()
        text_layout = QVBoxLayout(text_edit)
        text_layout.addWidget(QTextEdit("Example content"))
        sub.setWidget(text_edit)
        sub.setWindowTitle(f"Tab {len(self.mdi_area.subWindowList()) + 1}")
        self.mdi_area.addSubWindow(sub)
        sub.show()
        
        # Set up compact tabs after the first subwindow is added
        if len(self.mdi_area.subWindowList()) == 1:
            self.setup_compact_tabs()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 14))
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
