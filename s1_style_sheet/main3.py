import sys
import random
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QHBoxLayout, QVBoxLayout, QLabel,
    QPushButton, QFrame, QScrollArea,
    QLineEdit
)
from PySide6.QtCore import Qt, QTimer


class ChatApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Nexus Chat AI")
        self.resize(1100, 850)
        
        self.is_dark_mode = False  # Track current theme

        central = QWidget()
        self.setCentralWidget(central)

        root = QHBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # Sidebar
        sidebar = self.create_sidebar()
        root.addWidget(sidebar)

        # Main Chat Area
        main_layout = QVBoxLayout()
        root.addLayout(main_layout)

        header = self.create_header()
        main_layout.addWidget(header)

        # --- Message History Area ---
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setObjectName("ChatScroll")
        
        self.message_container = QWidget()
        self.message_container.setObjectName("MessageContainer")
        self.message_layout = QVBoxLayout(self.message_container)
        self.message_layout.setAlignment(Qt.AlignTop)
        self.message_layout.setSpacing(15)
        
        self.scroll.setWidget(self.message_container)
        main_layout.addWidget(self.scroll)

        # --- Input Area ---
        input_container = self.create_input_area()
        main_layout.addWidget(input_container)

        # Initial Theme Apply
        self.apply_theme()
        
        # Welcome message
        self.add_message("Hello! Theme support is now active. Try clicking the moon icon! 🌓", "bot")

    def create_sidebar(self):
        sidebar = QFrame()
        sidebar.setFixedWidth(260)
        sidebar.setObjectName("Sidebar")

        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(0, 0, 0, 0)

        title = QLabel("NEXUS CHAT")
        title.setObjectName("SidebarTitle")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        for name in ["New Chat", "History", "Models", "Settings"]:
            btn = QPushButton(name)
            btn.setObjectName("SidebarButton")
            layout.addWidget(btn)

        layout.addStretch()
        return sidebar

    def create_header(self):
        header = QFrame()
        header.setObjectName("Header")
        header.setFixedHeight(70)

        layout = QHBoxLayout(header)
        title = QLabel("Nexus AI Assistant")
        title.setObjectName("HeaderTitle")
        layout.addWidget(title)

        layout.addStretch()
        
        # Theme Toggle Button
        self.theme_btn = QPushButton("🌙 Dark Mode")
        self.theme_btn.setObjectName("ThemeToggle")
        self.theme_btn.clicked.connect(self.toggle_theme)
        layout.addWidget(self.theme_btn)

        avatar = QLabel("AI")
        avatar.setObjectName("Avatar")
        avatar.setAlignment(Qt.AlignCenter)
        layout.addWidget(avatar)

        return header

    def create_input_area(self):
        container = QFrame()
        container.setObjectName("InputArea")
        container.setFixedHeight(100)
        
        layout = QHBoxLayout(container)
        layout.setContentsMargins(20, 10, 20, 20)

        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Type a message...")
        self.input_field.setObjectName("ChatInput")
        self.input_field.returnPressed.connect(self.handle_send)
        layout.addWidget(self.input_field)

        send_btn = QPushButton("Send")
        send_btn.setObjectName("SendButton")
        send_btn.clicked.connect(self.handle_send)
        layout.addWidget(send_btn)

        return container

    def toggle_theme(self):
        self.is_dark_mode = not self.is_dark_mode
        self.theme_btn.setText("☀️ Light Mode" if self.is_dark_mode else "🌙 Dark Mode")
        self.apply_theme()

    def add_message(self, text, sender="user"):
        bubble_container = QWidget()
        bubble_layout = QHBoxLayout(bubble_container)
        bubble_layout.setContentsMargins(10, 5, 10, 5)

        bubble = QLabel(text)
        bubble.setWordWrap(True)
        bubble.setMaximumWidth(600)

        if sender == "user":
            bubble.setObjectName("UserBubble")
            bubble_layout.addStretch()
            bubble_layout.addWidget(bubble)
        else:
            bubble.setObjectName("BotBubble")
            bubble_layout.addWidget(bubble)
            bubble_layout.addStretch()

        self.message_layout.addWidget(bubble_container)
        
        # Auto-scroll
        QTimer.singleShot(50, lambda: self.scroll.verticalScrollBar().setValue(
            self.scroll.verticalScrollBar().maximum()
        ))

    def handle_send(self):
        text = self.input_field.text().strip()
        if text:
            self.add_message(text, "user")
            self.input_field.clear()
            QTimer.singleShot(600, self.bot_reply)

    def bot_reply(self):
        words = ["Nexus", "Dark", "Light", "Style", "Interface", "Python", "Qt", "Smooth", "Modern"]
        response = " ".join(random.sample(words, k=5)) + "."
        self.add_message(response, "bot")

    def apply_theme(self):
        if self.is_dark_mode:
            # DARK THEME
            self.setStyleSheet("""
                QWidget { font-family: Segoe UI; font-size: 14px; color: #e5e7eb; }
                #Sidebar { background: #111827; border-right: 1px solid #374151; }
                #SidebarTitle { background: #1f2937; padding: 20px; font-weight: bold; color: white; }
                #SidebarButton { text-align: left; padding: 12px 20px; border: none; color: #9ca3af; background: transparent; }
                #SidebarButton:hover { background: #374151; color: white; }
                
                #Header { background: #1f2937; border-bottom: 1px solid #374151; }
                #HeaderTitle { font-size: 18px; font-weight: 600; color: white; }
                #ThemeToggle { background: #374151; border: 1px solid #4b5563; padding: 5px 15px; border-radius: 5px; color: white; }
                #Avatar { background: #6366f1; border-radius: 18px; width: 36px; height: 36px; font-weight: bold; color: white; }

                #ChatScroll, #MessageContainer { background: #111827; border: none; }
                
                #UserBubble { background: #4f46e5; color: white; padding: 12px; border-radius: 15px; border-bottom-right-radius: 2px; }
                #BotBubble { background: #374151; color: #f3f4f6; padding: 12px; border-radius: 15px; border-bottom-left-radius: 2px; }

                #InputArea { background: #1f2937; border-top: 1px solid #374151; }
                #ChatInput { padding: 12px; border: 1px solid #4b5563; border-radius: 8px; background: #374151; color: white; }
                #SendButton { background: #6366f1; color: white; padding: 10px 25px; border-radius: 8px; font-weight: bold; }
            """)
        else:
            # LIGHT THEME
            self.setStyleSheet("""
                QWidget { font-family: Segoe UI; font-size: 14px; color: #1f2937; }
                #Sidebar { background: #312e81; color: white; }
                #SidebarTitle { background: #3730a3; padding: 20px; font-weight: bold; color: white; }
                #SidebarButton { text-align: left; padding: 12px 20px; border: none; color: #c7d2fe; background: transparent; }
                #SidebarButton:hover { background: #4338ca; color: white; }
                
                #Header { background: white; border-bottom: 1px solid #e5e7eb; }
                #HeaderTitle { font-size: 18px; font-weight: 600; color: #111827; }
                #ThemeToggle { background: #f3f4f6; border: 1px solid #d1d5db; padding: 5px 15px; border-radius: 5px; color: #374151; }
                #Avatar { background: #4f46e5; border-radius: 18px; width: 36px; height: 36px; font-weight: bold; color: white; }

                #ChatScroll, #MessageContainer { background: #f9fafb; border: none; }
                
                #UserBubble { background: #4f46e5; color: white; padding: 12px; border-radius: 15px; border-bottom-right-radius: 2px; }
                #BotBubble { background: #e5e7eb; color: #1f2937; padding: 12px; border-radius: 15px; border-bottom-left-radius: 2px; }

                #InputArea { background: white; border-top: 1px solid #e5e7eb; }
                #ChatInput { padding: 12px; border: 1px solid #d1d5db; border-radius: 8px; background: #f3f4f6; color: #1f2937; }
                #SendButton { background: #4f46e5; color: white; padding: 10px 25px; border-radius: 8px; font-weight: bold; }
            """)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = ChatApp()
    w.show()
    sys.exit(app.exec())