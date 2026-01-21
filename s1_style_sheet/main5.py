import sys
import random
import numpy as np
import pyqtgraph as pg  # Import pyqtgraph
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QHBoxLayout, QVBoxLayout, QLabel,
    QPushButton, QFrame, QScrollArea,
    QLineEdit, QTableWidget, QTableWidgetItem,
    QHeaderView
)
from PySide6.QtCore import Qt, QTimer

class Accordion(QWidget):
    def __init__(self, title, content):
        super().__init__()
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)
        self.layout.setSpacing(0)

        self.toggle_btn = QPushButton(f"▼ {title}")
        self.toggle_btn.setObjectName("AccordionButton")
        self.toggle_btn.setCheckable(True)
        self.toggle_btn.setChecked(True)
        self.toggle_btn.clicked.connect(self.toggle)

        self.content_area = QLabel(content)
        self.content_area.setWordWrap(True)
        self.content_area.setObjectName("AccordionContent")
        self.content_area.setContentsMargins(10, 10, 10, 10)

        self.layout.addWidget(self.toggle_btn)
        self.layout.addWidget(self.content_area)

    def toggle(self):
        if self.toggle_btn.isChecked():
            self.content_area.show()
            self.toggle_btn.setText(self.toggle_btn.text().replace("▶", "▼"))
        else:
            self.content_area.hide()
            self.toggle_btn.setText(self.toggle_btn.text().replace("▼", "▶"))

class ChatApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Nexus Chat AI - UI + Plots")
        self.resize(1100, 850)
        self.is_dark_mode = False 
        self.plots = [] # Keep track of plots to update theme later

        central = QWidget()
        self.setCentralWidget(central)
        root = QHBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        sidebar = self.create_sidebar()
        root.addWidget(sidebar)

        main_layout = QVBoxLayout()
        root.addLayout(main_layout)

        header = self.create_header()
        main_layout.addWidget(header)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setObjectName("ChatScroll")
        
        self.message_container = QWidget()
        self.message_container.setObjectName("MessageContainer")
        self.message_layout = QVBoxLayout(self.message_container)
        self.message_layout.setAlignment(Qt.AlignTop)
        self.message_layout.setSpacing(20)
        
        self.scroll.setWidget(self.message_container)
        main_layout.addWidget(self.scroll)

        input_container = self.create_input_area()
        main_layout.addWidget(input_container)

        self.apply_theme()
        self.add_message("Try: 'table', 'buttons', 'accordion', or 'plot' 📈", "bot")

    def create_sidebar(self):
        sidebar = QFrame(); sidebar.setFixedWidth(260); sidebar.setObjectName("Sidebar")
        layout = QVBoxLayout(sidebar); layout.setContentsMargins(0, 0, 0, 0)
        title = QLabel("NEXUS CHAT"); title.setObjectName("SidebarTitle"); title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        for name in ["New Chat", "History", "Models", "Settings"]:
            btn = QPushButton(name); btn.setObjectName("SidebarButton"); layout.addWidget(btn)
        layout.addStretch(); return sidebar

    def create_header(self):
        header = QFrame(); header.setObjectName("Header"); header.setFixedHeight(70)
        layout = QHBoxLayout(header)
        title = QLabel("Nexus AI Assistant"); title.setObjectName("HeaderTitle"); layout.addWidget(title)
        layout.addStretch()
        self.theme_btn = QPushButton("🌙 Dark Mode"); self.theme_btn.setObjectName("ThemeToggle")
        self.theme_btn.clicked.connect(self.toggle_theme); layout.addWidget(self.theme_btn)
        avatar = QLabel("AI"); avatar.setObjectName("Avatar"); avatar.setAlignment(Qt.AlignCenter); layout.addWidget(avatar)
        return header

    def create_input_area(self):
        container = QFrame(); container.setObjectName("InputArea"); container.setFixedHeight(100)
        layout = QHBoxLayout(container); layout.setContentsMargins(20, 10, 20, 20)
        self.input_field = QLineEdit(); self.input_field.setPlaceholderText("Type 'plot'..."); self.input_field.setObjectName("ChatInput")
        self.input_field.returnPressed.connect(self.handle_send); layout.addWidget(self.input_field)
        send_btn = QPushButton("Send"); send_btn.setObjectName("SendButton"); send_btn.clicked.connect(self.handle_send); layout.addWidget(send_btn)
        return container

    def toggle_theme(self):
        self.is_dark_mode = not self.is_dark_mode
        self.theme_btn.setText("☀️ Light Mode" if self.is_dark_mode else "🌙 Dark Mode")
        self.apply_theme()
        
        # Update existing plots
        bg = '#111827' if self.is_dark_mode else '#ffffff'
        for plot in self.plots:
            plot.setBackground(bg)

    def add_message(self, text, sender="user", widget=None):
        bubble_container = QWidget()
        bubble_outer_layout = QHBoxLayout(bubble_container)
        
        bubble_frame = QFrame()
        bubble_frame.setObjectName("UserBubble" if sender == "user" else "BotBubble")
        bubble_v_layout = QVBoxLayout(bubble_frame)

        label = QLabel(text)
        label.setWordWrap(True)
        label.setStyleSheet("border: none; background: transparent;")
        bubble_v_layout.addWidget(label)

        if widget:
            bubble_v_layout.addWidget(widget)

        if sender == "user":
            bubble_outer_layout.addStretch()
            bubble_outer_layout.addWidget(bubble_frame)
        else:
            bubble_outer_layout.addWidget(bubble_frame)
            bubble_outer_layout.addStretch()

        self.message_layout.addWidget(bubble_container)
        QTimer.singleShot(50, lambda: self.scroll.verticalScrollBar().setValue(self.scroll.verticalScrollBar().maximum()))

    def handle_send(self):
        text = self.input_field.text().strip()
        if text:
            self.add_message(text, "user")
            self.input_field.clear()
            QTimer.singleShot(500, lambda: self.bot_logic(text.lower()))

    def bot_logic(self, query):
        if "table" in query:
            table = QTableWidget(3, 2)
            table.setHorizontalHeaderLabels(["Key", "Value"])
            table.setItem(0,0, QTableWidgetItem("Status")); table.setItem(0,1, QTableWidgetItem("Online"))
            table.setFixedHeight(120); table.setObjectName("ChatTable")
            table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
            self.add_message("Data Table:", "bot", table)
        
        elif "plot" in query or "graph" in query:
            # Create a pyqtgraph PlotWidget
            pw = pg.PlotWidget()
            pw.setFixedHeight(250)
            pw.setMinimumWidth(400)
            pw.setBackground('#111827' if self.is_dark_mode else '#ffffff')
            
            # Generate random data
            x = np.arange(100)
            y = np.random.normal(size=100).cumsum()
            
            # Plot with styling
            pen = pg.mkPen(color='#818cf8', width=2)
            pw.plot(x, y, pen=pen)
            
            self.plots.append(pw) # Track it for theme switching
            self.add_message("Here is a live performance plot:", "bot", pw)

        elif "button" in query:
            btn_container = QWidget(); btn_layout = QHBoxLayout(btn_container)
            for i in range(2):
                b = QPushButton(f"Action {i+1}"); b.setObjectName("InlineButton"); btn_layout.addWidget(b)
            self.add_message("Choose an action:", "bot", btn_container)

        elif "accordion" in query:
            acc = Accordion("Detailed Logs", "Memory: 4GB\nCPU: 12%\nUptime: 24h")
            self.add_message("System details:", "bot", acc)
        else:
            self.add_message("I support 'table', 'plot', 'accordion', and 'buttons'.", "bot")

    def apply_theme(self):
        # Dark theme vs Light theme QSS (Same as previous, with additions)
        if self.is_dark_mode:
            self.setStyleSheet("""
                QWidget { font-family: Segoe UI; font-size: 14px; color: #e5e7eb; }
                #Sidebar { background: #111827; border-right: 1px solid #374151; }
                #SidebarTitle { background: #1f2937; padding: 20px; font-weight: bold; color: white; }
                #SidebarButton { text-align: left; padding: 12px 20px; border: none; color: #9ca3af; background: transparent; }
                #SidebarButton:hover { background: #374151; color: white; }
                #Header { background: #1f2937; border-bottom: 1px solid #374151; }
                #ThemeToggle { background: #374151; border: 1px solid #4b5563; padding: 5px 15px; border-radius: 5px; }
                #Avatar { background: #6366f1; border-radius: 18px; width: 36px; height: 36px; }
                #ChatScroll, #MessageContainer { background: #111827; border: none; }
                #UserBubble { background: #4f46e5; color: white; padding: 12px; border-radius: 12px; }
                #BotBubble { background: #1f2937; padding: 12px; border-radius: 12px; border: 1px solid #374151; }
                #ChatTable { background: #374151; color: white; border: 1px solid #4b5563; }
                #InlineButton { background: #4f46e5; color: white; border-radius: 4px; padding: 6px; }
                #AccordionButton { background: #374151; color: #818cf8; font-weight: bold; text-align: left; border: none; padding: 8px; }
                #AccordionContent { background: #111827; border-left: 2px solid #818cf8; color: #9ca3af; }
                #InputArea { background: #1f2937; border-top: 1px solid #374151; }
                #ChatInput { padding: 12px; border: 1px solid #4b5563; border-radius: 8px; background: #374151; color: white; }
                #SendButton { background: #6366f1; color: white; padding: 10px 25px; border-radius: 8px; font-weight: bold; }
            """)
        else:
            self.setStyleSheet("""
                QWidget { font-family: Segoe UI; font-size: 14px; color: #1f2937; }
                #Sidebar { background: #312e81; color: white; }
                #SidebarTitle { background: #3730a3; padding: 20px; font-weight: bold; color: white; }
                #SidebarButton { text-align: left; padding: 12px 20px; border: none; color: #c7d2fe; background: transparent; }
                #Header { background: white; border-bottom: 1px solid #e5e7eb; }
                #ThemeToggle { background: #f3f4f6; border: 1px solid #d1d5db; padding: 5px 15px; border-radius: 5px; }
                #Avatar { background: #4f46e5; border-radius: 18px; width: 36px; height: 36px; }
                #ChatScroll, #MessageContainer { background: #f9fafb; border: none; }
                #UserBubble { background: #4f46e5; color: white; padding: 12px; border-radius: 12px; }
                #BotBubble { background: white; padding: 12px; border-radius: 12px; border: 1px solid #e5e7eb; }
                #ChatTable { background: white; border: 1px solid #d1d5db; }
                #InlineButton { background: #e0e7ff; color: #4338ca; border: 1px solid #c7d2fe; border-radius: 4px; padding: 6px; }
                #AccordionButton { background: #f3f4f6; color: #4f46e5; font-weight: bold; text-align: left; border: none; padding: 8px; }
                #AccordionContent { background: white; border-left: 2px solid #4f46e5; color: #4b5563; }
                #InputArea { background: white; border-top: 1px solid #e5e7eb; }
                #ChatInput { padding: 12px; border: 1px solid #d1d5db; border-radius: 8px; background: #f3f4f6; }
                #SendButton { background: #4f46e5; color: white; padding: 10px 25px; border-radius: 8px; font-weight: bold; }
            """)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = ChatApp()
    w.show()
    sys.exit(app.exec())