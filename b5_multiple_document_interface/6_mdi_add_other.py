import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem,
    QTabWidget, QTextEdit, QFrame, QMenuBar, QMenu,
    QStatusBar, QToolBar, QLabel, QPushButton, QMdiArea, QMdiSubWindow, QTabBar
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QIcon, QAction


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # ---------------- ToolBar (Top Strip) ----------------
        tool_bar = QToolBar("Main Toolbar")
        tool_bar.setMovable(False)
        self.addToolBar(Qt.TopToolBarArea, tool_bar)

        run_action = QAction(QIcon(), "New", self)
        save_action = QAction(QIcon(), "Save", self)
        load_action = QAction(QIcon(), "Load", self)
        add_mdi_action = QAction(QIcon(), "Add Tab", self)
        close_all_mdi_action = QAction(QIcon(), "Close All Tabs", self)
        
        add_mdi_action.triggered.connect(self.add_subwindow)
        close_all_mdi_action.triggered.connect(self.close_all_tabs)
        
        tool_bar.addAction(run_action)
        tool_bar.addAction(save_action)
        tool_bar.addAction(load_action)
        tool_bar.addAction(add_mdi_action)
        tool_bar.addAction(close_all_mdi_action)

        # ---------------- Explorer (Left Panel) ----------------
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
        
        sidebar_frame = QFrame()
        sidebar_frame.setFrameShape(QFrame.StyledPanel)  # Add a visible frame
        sidebar_layout = QVBoxLayout(sidebar_frame)
        sidebar_layout.addWidget(self.tree)

        # ---------------- MDI Area with frame (Right Panel Top) ----------------
        self.mdi_area = QMdiArea()
        self.mdi_area.setViewMode(QMdiArea.TabbedView)  # Tabbed interface
        self.mdi_area.setTabsClosable(True)
        self.mdi_area.setTabsMovable(True)

        content_frame = QFrame()
        content_frame.setFrameShape(QFrame.StyledPanel)  # Add frame
        content_layout = QVBoxLayout(content_frame)
        content_layout.addWidget(self.mdi_area)
        
        # ---------------- Log Tabs (Right Panel Bottom) ----------------
        self.tabs = QTabWidget()
        log1 = QTextEdit()
        log1.setReadOnly(True)
        log1.setPlainText("// Hello\n")
        
        log2 = QTextEdit()
        log2.setPlainText("A ----> Hydrogen\n")

        self.tabs.addTab(log1, "Log")
        self.tabs.addTab(log2, "Symbols")
        
        log_frame = QFrame()
        log_frame.setFrameShape(QFrame.StyledPanel)  # Add frame
        log_layout = QVBoxLayout(log_frame)
        log_layout.addWidget(self.tabs)
        
        # ---------------- Splitter ----------------
        content_splitter = QSplitter(Qt.Vertical)  # editor + terminal
        content_splitter.addWidget(content_frame)
        content_splitter.addWidget(log_frame)
        content_splitter.setSizes([400, 150])
        
        splitter = QSplitter(Qt.Horizontal)
        splitter.addWidget(sidebar_frame)  # Left panel
        splitter.addWidget(content_splitter) # Right panel
        splitter.setSizes([100, 500])

        self.add_subwindow()

        # ---------------- Main Layout ----------------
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
    window.resize(1260, 750)
    
    # Move window to right top corner
    screen = app.primaryScreen()
    screen_geometry = screen.availableGeometry()
    window.setWindowTitle("MDI Tab in Splitter")
    win_size = window.size()
    x = screen_geometry.right() - win_size.width()
    y = screen_geometry.top()
    window.move(x, y)

    window.show()
    sys.exit(app.exec())
