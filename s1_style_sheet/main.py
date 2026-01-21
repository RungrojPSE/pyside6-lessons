import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QHBoxLayout, QVBoxLayout, QLabel,
    QPushButton, QFrame, QGridLayout,
    QTableWidget, QTableWidgetItem, QHeaderView
)
from PySide6.QtCore import Qt


class Dashboard(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Nexus Admin")
        self.resize(1300, 800)

        central = QWidget()
        self.setCentralWidget(central)

        root = QHBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)

        # Sidebar
        sidebar = self.create_sidebar()
        root.addWidget(sidebar)

        # Main area
        main = QVBoxLayout()
        root.addLayout(main)

        header = self.create_header()
        main.addWidget(header)

        body = self.create_body()
        main.addWidget(body)

        self.apply_qss()

    # ---------------- Sidebar ----------------
    def create_sidebar(self):
        sidebar = QFrame()
        sidebar.setFixedWidth(260)
        sidebar.setObjectName("Sidebar")

        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(0, 0, 0, 0)

        title = QLabel("NEXUS ADMIN")
        title.setObjectName("SidebarTitle")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        for name in ["Dashboard", "Customers", "Orders", "Sales", "Settings"]:
            btn = QPushButton(name)
            btn.setObjectName("SidebarButton")
            layout.addWidget(btn)

        layout.addStretch()
        return sidebar

    # ---------------- Header ----------------
    def create_header(self):
        header = QFrame()
        header.setObjectName("Header")
        header.setFixedHeight(70)

        layout = QHBoxLayout(header)

        title = QLabel("Dashboard Overview")
        title.setObjectName("HeaderTitle")
        layout.addWidget(title)

        layout.addStretch()

        notif = QPushButton("🔔")
        notif.setObjectName("IconButton")
        layout.addWidget(notif)

        avatar = QLabel("JD")
        avatar.setObjectName("Avatar")
        avatar.setAlignment(Qt.AlignCenter)
        layout.addWidget(avatar)

        return header

    # ---------------- Body ----------------
    def create_body(self):
        body = QWidget()
        body.setObjectName("Body")

        layout = QVBoxLayout(body)

        # Stats cards
        grid = QGridLayout()
        grid.addWidget(self.stat_card("👥", "Total Users", "12,450", "indigo"), 0, 0)
        grid.addWidget(self.stat_card("💰", "Total Revenue", "$45,210", "green"), 0, 1)
        grid.addWidget(self.stat_card("🛒", "Total Orders", "1,240", "blue"), 0, 2)
        grid.addWidget(self.stat_card("📈", "Growth", "+12.5%", "red"), 0, 3)
        layout.addLayout(grid)

        # Table
        table = self.create_table()
        layout.addWidget(table)

        return body

    # ---------------- Cards ----------------
    def stat_card(self, icon, label, value, color):
        card = QFrame()
        card.setObjectName(f"Card-{color}")

        layout = QHBoxLayout(card)

        icon_lbl = QLabel(icon)
        icon_lbl.setObjectName("CardIcon")
        layout.addWidget(icon_lbl)

        v = QVBoxLayout()
        lbl = QLabel(label)
        lbl.setObjectName("CardLabel")
        val = QLabel(value)
        val.setObjectName("CardValue")
        v.addWidget(lbl)
        v.addWidget(val)

        layout.addLayout(v)
        return card

    # ---------------- Table ----------------
    def create_table(self):
        table = QTableWidget(3, 5)
        table.setObjectName("Table")
        table.setHorizontalHeaderLabels(
            ["Customer", "Product", "Amount", "Status", "Date"]
        )

        data = [
            ("Alex Smith", "MacBook Pro M2", "$2,499", "Completed", "Oct 24, 2023"),
            ("Sarah Johnson", "iPhone 15 Pro", "$999", "Pending", "Oct 23, 2023"),
            ("Mike Ross", "MX Master", "$99", "Cancelled", "Oct 22, 2023"),
        ]

        for r, row in enumerate(data):
            for c, val in enumerate(row):
                table.setItem(r, c, QTableWidgetItem(val))

        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        table.verticalHeader().setVisible(False)
        table.setAlternatingRowColors(True)

        return table

    # ---------------- QSS ----------------
    def apply_qss(self):
        self.setStyleSheet("""
        /* Global */
        QWidget {
            font-family: Segoe UI;
            font-size: 14px;
        }

        /* Sidebar */
        #Sidebar {
            background: #312e81;
            color: white;
        }
        #SidebarTitle {
            background: #3730a3;
            padding: 20px;
            font-size: 18px;
            font-weight: bold;
        }
        QPushButton#SidebarButton {
            text-align: left;
            padding: 12px 20px;
            border-radius: 8px;
            color: #c7d2fe;
        }
        QPushButton#SidebarButton:hover {
            background: #3730a3;
            color: white;
        }

        /* Header */
        #Header {
            background: white;
            border-bottom: 1px solid #e5e7eb;
        }
        #HeaderTitle {
            font-size: 22px;
            font-weight: 600;
        }
        QPushButton#IconButton {
            border: none;
            font-size: 18px;
        }
        #Avatar {
            background: #4f46e5;
            color: white;
            border-radius: 18px;
            width: 36px;
            height: 36px;
            font-weight: bold;
        }

        /* Body */
        #Body {
            background: #f3f4f6;
            padding: 20px;
        }

        /* Cards */
        QFrame[id^="Card"] {
            background: white;
            border-radius: 12px;
            padding: 16px;
            border: 1px solid #e5e7eb;
        }
        #CardIcon {
            font-size: 28px;
            margin-right: 12px;
        }
        #CardLabel {
            color: #6b7280;
        }
        #CardValue {
            font-size: 22px;
            font-weight: bold;
            color: #111827;
        }

        /* Table */
        QTableWidget {
            background: white;
            border-radius: 12px;
            border: 1px solid #e5e7eb;
            gridline-color: #e5e7eb;
        }
        QHeaderView::section {
            background: #f9fafb;
            padding: 8px;
            border: none;
            font-weight: 600;
            color: #4b5563;
        }
        """)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = Dashboard()
    w.show()
    sys.exit(app.exec())
