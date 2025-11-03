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
        
        # ---------------- Menu Bar ----------------
        menubar = self.menuBar()

        # File Menu
        file_menu = menubar.addMenu("&File")

        new_action = QAction(QIcon.fromTheme("document-new"), "New", self)
        open_action = QAction(QIcon.fromTheme("document-open"), "Open Context", self)
        save_action = QAction(QIcon.fromTheme("document-save"), "Save Context", self)
        exit_action = QAction(QIcon.fromTheme("application-exit"), "Exit", self)

        exit_action.triggered.connect(self.close)
        
        # Store actions for controller access
        self.open_action = open_action
        self.save_action = save_action

        file_menu.addAction(new_action)
        file_menu.addAction(open_action)
        file_menu.addAction(save_action)
        file_menu.addSeparator()
        file_menu.addAction(exit_action)

        # Edit Menu (example)
        edit_menu = menubar.addMenu("&Edit")
        copy_action = QAction(QIcon.fromTheme("edit-copy"), "Copy", self)
        paste_action = QAction(QIcon.fromTheme("edit-paste"), "Paste", self)
        edit_menu.addAction(copy_action)
        edit_menu.addAction(paste_action)

        # View Menu (example)
        view_menu = menubar.addMenu("&View")
        toggle_toolbar_action = QAction("Toggle Toolbars", self, checkable=True)
        toggle_toolbar_action.setChecked(True)
        toggle_toolbar_action.triggered.connect(self.toggle_toolbars)
        view_menu.addAction(toggle_toolbar_action)

        # ---------------- ToolBars ----------------
        tool_bar1 = QToolBar("First Toolbar")
        tool_bar1.setMovable(True)
        tool_bar1.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
        
        tool_bar2 = QToolBar("Second Toolbar")
        tool_bar2.setMovable(True)
        tool_bar2.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
        
        self.addToolBar(Qt.TopToolBarArea, tool_bar1)
        self.addToolBar(Qt.TopToolBarArea, tool_bar2)

        # ToolBar actions
        add_mdi_action = QAction(QIcon.fromTheme("mail-message-new"), "New Tab", self)
        close_all_mdi_action = QAction(QIcon.fromTheme("edit-clear"), "Close All", self)
        add_mdi_action.triggered.connect(self.add_subwindow)
        close_all_mdi_action.triggered.connect(self.close_all_tabs)

        tool_bar1.addAction(new_action)
        tool_bar1.addAction(open_action)
        tool_bar1.addAction(save_action)
        tool_bar2.addAction(add_mdi_action)
        tool_bar2.addAction(close_all_mdi_action)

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
        sidebar_frame.setFrameShape(QFrame.StyledPanel)
        sidebar_layout = QVBoxLayout(sidebar_frame)
        sidebar_layout.addWidget(self.tree)

        # ---------------- MDI Area ----------------
        self.mdi_area = QMdiArea()
        self.mdi_area.setViewMode(QMdiArea.TabbedView)
        self.mdi_area.setTabsClosable(True)
        self.mdi_area.setTabsMovable(True)

        content_frame = QFrame()
        content_frame.setFrameShape(QFrame.StyledPanel)
        content_layout = QVBoxLayout(content_frame)
        content_layout.addWidget(self.mdi_area)
        
        # ---------------- Log Tabs ----------------
        self.tabs = QTabWidget()
        log1 = QTextEdit()
        log1.setReadOnly(True)
        log1.setPlainText("// Hello\n")
        
        log2 = QTextEdit()
        log2.setPlainText("A ----> Hydrogen\n")

        self.tabs.addTab(log1, "Log")
        self.tabs.addTab(log2, "Symbols")
        
        log_frame = QFrame()
        log_frame.setFrameShape(QFrame.StyledPanel)
        log_layout = QVBoxLayout(log_frame)
        log_layout.addWidget(self.tabs)
        
        # ---------------- Splitter ----------------
        content_splitter = QSplitter(Qt.Vertical)
        content_splitter.addWidget(content_frame)
        content_splitter.addWidget(log_frame)
        content_splitter.setSizes([400, 150])
        
        splitter = QSplitter(Qt.Horizontal)
        splitter.addWidget(sidebar_frame)
        splitter.addWidget(content_splitter)
        splitter.setSizes([100, 500])

        self.add_subwindow()

        # ---------------- Main Layout ----------------
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.addWidget(splitter)
        self.setCentralWidget(container)

        # ---------------- Status Bar ----------------
        self.setStatusBar(QStatusBar())
        self.statusBar().showMessage("Ready")

    # ---------------- Helper Methods ----------------
    def setup_compact_tabs(self):
        tab_bar = self.mdi_area.findChild(QTabBar)
        if tab_bar:
            tab_bar.setExpanding(False)
            tab_bar.setUsesScrollButtons(True)
            tab_bar.setStyleSheet("QTabBar::tab { min-width: 150px; }")

    def close_all_tabs(self):
        for sub in self.mdi_area.subWindowList():
            sub.setAttribute(Qt.WA_DeleteOnClose)
            sub.close()

    def populate_tree(self, navigation_nodes):
        """Populate the tree with navigation nodes"""
        self.tree.clear()
        for node in navigation_nodes:
            self._add_tree_item(None, node)

    def _add_tree_item(self, parent, node):
        """Recursively add tree items"""
        if parent is None:
            item = QTreeWidgetItem(self.tree)
        else:
            item = QTreeWidgetItem(parent)
        
        item.setText(0, node.title)
        
        # Set icon if available
        if node.icon:
            item.setIcon(0, QIcon(node.icon))
        
        # Add children recursively
        for child in node.children:
            self._add_tree_item(item, child)
        
        # Expand all items by default
        item.setExpanded(True)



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

    def toggle_toolbars(self, checked):
        for toolbar in self.findChildren(QToolBar):
            toolbar.setVisible(checked)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 14))
    window = MainWindow()
    window.resize(1200, 500)
    
    screen = app.primaryScreen()
    screen_geometry = screen.availableGeometry()
    window.setWindowTitle("MDI Tab in Splitter")
    win_size = window.size()
    x = screen_geometry.right() - win_size.width()
    y = screen_geometry.top()
    window.move(x, y)

    window.showMaximized()
    sys.exit(app.exec())
