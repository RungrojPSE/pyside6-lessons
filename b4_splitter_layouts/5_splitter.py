import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem,
    QTabWidget, QTextEdit, QFrame, QMenuBar, QMenu,
    QStatusBar, QToolBar, QLabel, QMdiArea, QMdiSubWindow,
    QFormLayout, QLineEdit, QPushButton, QComboBox, QSpinBox,
    QDateEdit, QCheckBox, QTextBrowser
)
from PySide6.QtCore import Qt, QDate
from PySide6.QtGui import QFont, QIcon, QAction

# Import page widgets and navigation model
from page1 import Page1Widget
from page2 import Page2Widget
from page1_child1 import Page1Child1Widget
from navigation_model import Navigation


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mini App Demo")
        
        # Initialize navigation structure
        self.setup_navigation()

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
        self.tree.setStyleSheet("""
            QTreeWidget::item { 
                height: 32px; 
                padding: 4px;
                border-bottom: 1px solid #e1e1e1;
            }
            QTreeWidget::item:hover {
                background-color: #f3f2f1;
            }
            QTreeWidget::item:selected {
                background-color: #0078d4;
                color: white;
            }
        """)
        
        # Build tree from navigation structure
        self.build_tree_from_navigation()
        
        # Connect tree item clicks to open tabs
        self.tree.itemClicked.connect(self.on_tree_item_clicked)

        # ---------------- Tab Widget for Forms ----------------
        self.tabs = QTabWidget()
        self.tabs.setTabsClosable(False)  # Disable close buttons
        self.tabs.setMovable(True)
        self.tabs.setUsesScrollButtons(True)
        
        # Style the tabs to be consistent
        # self.tabs.setStyleSheet("""
        #     QTabWidget::pane {
        #         border: 1px solid #c0c0c0;
        #         top: -1px;
        #         background-color: white;
        #     }
        #     QTabWidget::tab-bar {
        #         left: 5px;
        #     }
        #     QTabBar::tab {
        #         background-color: #f0f0f0;
        #         border: 1px solid #c0c0c0;
        #         border-bottom-color: #C2C7CB;
        #         border-top-left-radius: 4px;
        #         border-top-right-radius: 4px;
        #         min-width: 120px;
        #         max-width: 200px;
        #         padding: 8px 12px;
        #         margin-right: 2px;
        #     }
        #     QTabBar::tab:selected {
        #         background-color: white;
        #         border-color: #0078d4;
        #         border-bottom-color: white;
        #     }
        #     QTabBar::tab:hover:!selected {
        #         background-color: #e5e5e5;
        #     }
        #     QTabBar::tab:selected {
        #         margin-left: 0px;
        #         margin-right: 0px;
        #     }
        # """)
        
        # ---------------- Log Tabs ----------------
        self.logs = QTabWidget()
        log1 = QTextEdit()
        log1.setPlainText("// Hello World\n")
        log1.setReadOnly(True)
        
        log2 = QTextEdit()
        log2.setPlainText("// Command\n")

        self.logs.addTab(log1, "log1")
        self.logs.addTab(log2, "log2")

        # ---------------- Splitters ----------------
        splitter2 = QSplitter(Qt.Vertical)  # editor + terminal
        splitter2.addWidget(self.tabs)
        splitter2.addWidget(self.logs)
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

    def setup_navigation(self):
        """Setup navigation structure using the Navigation model"""
        # Create navigation structure
        self.navigation_root = Navigation(
            name="Root",
            children=[
                Navigation(
                    name="1. Page 1",
                    form_class=Page1Widget,
                    children=[
                        Navigation(
                            name="1.1 Child Page 1",
                            form_class=Page1Child1Widget
                        )
                    ]
                ),
                Navigation(
                    name="2. Page 2",
                    form_class=Page2Widget
                ),
                Navigation(
                    name="3. Documentation",
                    children=[
                        Navigation(
                            name="3.1 User Manual",
                        ),
                        Navigation(
                            name="3.2 API Reference",
                        )
                    ]
                )
            ]
        )
    
    def build_tree_from_navigation(self):
        """Build tree widget from navigation structure"""
        def add_navigation_to_tree(nav_item, parent_item=None):
            tree_item = QTreeWidgetItem([nav_item.name])
            
            # Store navigation reference in the tree item
            tree_item.setData(0, Qt.UserRole, nav_item)
            
            # Add parent once
            if parent_item is None:
                if nav_item.name != "Root":  # Don't add root item
                    self.tree.addTopLevelItem(tree_item)
            else:
                parent_item.addChild(tree_item)
            
            # Add children
            for child in nav_item.children:
                if nav_item.name == "Root":
                    add_navigation_to_tree(child, None) # First visit
                else:
                    add_navigation_to_tree(child, tree_item)
        
        # Build tree from navigation
        add_navigation_to_tree(self.navigation_root)
        self.tree.expandAll()

    def on_tree_item_clicked(self, item):
        """Handle tree item clicks to open corresponding tabs"""
        nav_item = item.data(0, Qt.UserRole)
        if not nav_item or not nav_item.has_form():
            return
        
        item_name = nav_item.name
        
        # Check if tab is already open
        for i in range(self.tabs.count()):
            if self.tabs.tabText(i) == item_name:
                self.tabs.setCurrentIndex(i)
                return
        
        # Create new tab with the form widget
        try:
            form_widget = nav_item.form_class()
            
            # Connect form signals if they exist
            self.connect_form_signals(form_widget)
            
            # Add tab
            tab_index = self.tabs.addTab(form_widget, item_name)
            self.tabs.setCurrentIndex(tab_index)
            
        except Exception as e:
            print(f"Error creating form for {item_name}: {e}")
    
    def connect_form_signals(self, form_widget):
        """Connect form widget signals to handlers"""
        if hasattr(form_widget, 'form_saved'):
            form_widget.form_saved.connect(self.on_form_saved)
        if hasattr(form_widget, 'form_cancelled'):
            form_widget.form_cancelled.connect(self.on_form_cancelled)
        if hasattr(form_widget, 'project_created'):
            form_widget.project_created.connect(self.on_project_created)
        if hasattr(form_widget, 'draft_saved'):
            form_widget.draft_saved.connect(self.on_draft_saved)
        if hasattr(form_widget, 'task_added'):
            form_widget.task_added.connect(self.on_task_added)
        if hasattr(form_widget, 'task_updated'):
            form_widget.task_updated.connect(self.on_task_updated)
        if hasattr(form_widget, 'task_deleted'):
            form_widget.task_deleted.connect(self.on_task_deleted)
    
    def on_form_saved(self, data):
        """Handle form saved signal"""
        print(f"Form saved: {data}")
        # Add to logs
        self.add_log_message(f"User information saved: {data.get('name', 'Unknown')}")
    
    def on_form_cancelled(self):
        """Handle form cancelled signal"""
        print("Form cancelled")
        self.add_log_message("Form operation cancelled")
    
    def on_project_created(self, data):
        """Handle project created signal"""
        print(f"Project created: {data}")
        self.add_log_message(f"Project created: {data.get('project_name', 'Unknown')}")
    
    def on_draft_saved(self, data):
        """Handle draft saved signal"""
        print(f"Draft saved: {data}")
        self.add_log_message(f"Project draft saved: {data.get('project_name', 'Unknown')}")
    
    def on_task_added(self, data):
        """Handle task added signal"""
        print(f"Task added: {data}")
        self.add_log_message(f"Task added: {data.get('task_name', 'Unknown')}")
    
    def on_task_updated(self, data):
        """Handle task updated signal"""
        print(f"Task updated: {data}")
        self.add_log_message(f"Task updated: {data.get('task_name', 'Unknown')}")
    
    def on_task_deleted(self, task_id):
        """Handle task deleted signal"""
        print(f"Task deleted: {task_id}")
        self.add_log_message(f"Task deleted: {task_id}")
    
    def add_log_message(self, message):
        """Add message to the log"""
        if hasattr(self, 'logs'):
            current_widget = self.logs.currentWidget()
            if isinstance(current_widget, QTextEdit):
                current_widget.append(f"[{QDate.currentDate().toString()}] {message}")

    def create_page1_form(self):
        """Deprecated - kept for compatibility"""
        return Page1Widget()

    def create_page2_form(self):
        """Deprecated - kept for compatibility"""
        return Page2Widget()

    def create_child_page1_form(self):
        """Deprecated - kept for compatibility"""
        return Page1Child1Widget()


        
if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 14))

    window = MainWindow()
    window.resize(1200, 700)
    window.show()

    sys.exit(app.exec())
