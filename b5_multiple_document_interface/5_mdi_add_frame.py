import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QSplitter, QPushButton, QMdiArea, QMdiSubWindow, QTextEdit, QTabBar, QFrame
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MDI Tab in Splitter")
        self.resize(1260, 750)

        # --- Sidebar with frame ---
        sidebar_widget = QWidget()
        sidebar_layout = QVBoxLayout(sidebar_widget)

        add_button = QPushButton("Add Tab")
        add_button.clicked.connect(self.add_subwindow)
        sidebar_layout.addWidget(add_button)

        close_button = QPushButton("Close All Tabs")
        close_button.clicked.connect(self.close_all_tabs)
        sidebar_layout.addWidget(close_button)

        sidebar_layout.addStretch()

        sidebar_frame = QFrame()
        sidebar_frame.setFrameShape(QFrame.StyledPanel)  # Add a visible frame
        sidebar_frame.setLayout(sidebar_layout)

        # --- MDI Area with frame ---
        self.mdi_area = QMdiArea()
        self.mdi_area.setViewMode(QMdiArea.TabbedView)  # Tabbed interface
        self.mdi_area.setTabsClosable(True)
        self.mdi_area.setTabsMovable(True)

        mdi_frame = QFrame()
        mdi_layout = QVBoxLayout(mdi_frame)
        mdi_layout.addWidget(self.mdi_area)
        mdi_frame.setFrameShape(QFrame.StyledPanel)  # Add frame
        mdi_frame.setLayout(mdi_layout)

        # --- Splitter ---
        splitter = QSplitter(Qt.Horizontal)
        splitter.addWidget(sidebar_frame)  # Left panel
        splitter.addWidget(mdi_frame)      # Right panel (MDI)
        splitter.setSizes([150, 1100])

        self.add_subwindow()

        # --- Main Layout ---
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.addWidget(splitter)
        self.setCentralWidget(container)

    def setup_compact_tabs(self):
        tab_bar = self.mdi_area.findChild(QTabBar)
        if tab_bar:
            tab_bar.setExpanding(False)
            tab_bar.setUsesScrollButtons(True)
            tab_bar.setStyleSheet("""
                QTabBar::tab {
                    min-width: 150px;
                }
            """)

    def close_all_tabs(self):
        for sub in self.mdi_area.subWindowList():
            sub.setAttribute(Qt.WA_DeleteOnClose)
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

        if len(self.mdi_area.subWindowList()) == 1:
            self.setup_compact_tabs()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 14))
    window = MainWindow()

    # Move window to right top corner
    screen = app.primaryScreen()
    screen_geometry = screen.availableGeometry()
    win_size = window.size()
    x = screen_geometry.right() - win_size.width()
    y = screen_geometry.top()
    window.move(x, y)

    window.show()
    sys.exit(app.exec())
