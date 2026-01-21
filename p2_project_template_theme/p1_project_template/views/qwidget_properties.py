from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem,
    QLabel, QPushButton, QHBoxLayout
)
from PySide6.QtCore import Qt
import sys
from typing import Optional, List

from entities.compounds_ent import PropertyValue


# --- Widget to display property data ---
class PropertiesPopup(QWidget):
    def __init__(self, properties: List[PropertyValue], parent=None):
        super().__init__(parent)
        self.setWindowTitle("Properties")
        self.resize(600, 300)

        layout = QVBoxLayout(self)

        # Table setup
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Name", "Symbol", "Unit", "Value"])
        self.table.setRowCount(len(properties))

        # Fill table with data
        for row, prop in enumerate(properties):
            self.table.setItem(row, 0, QTableWidgetItem(str(prop.id) if prop.id else ""))
            self.table.setItem(row, 1, QTableWidgetItem(prop.name))
            self.table.setItem(row, 2, QTableWidgetItem(prop.symbol or ""))
            self.table.setItem(row, 3, QTableWidgetItem(prop.unit or ""))
            self.table.setItem(row, 4, QTableWidgetItem(str(prop.value)))

        # Resize columns to content
        self.table.resizeColumnsToContents()

        # Optional: Add close button
        btn_layout = QHBoxLayout()
        close_btn = QPushButton("Close")
        close_btn.clicked.connect(self.close)
        btn_layout.addStretch()
        btn_layout.addWidget(close_btn)

        layout.addWidget(QLabel("<b>Chemical Property Definitions</b>"))
        layout.addWidget(self.table)
        layout.addLayout(btn_layout)


# --- Create sample data ---
def sample_properties() -> List[PropertyValue]:
    return [
        PropertyValue(id=1, name="Molecular Weight", symbol="Mw", unit="g/mol", value=18.015),
        PropertyValue(id=2, name="Boiling Point", symbol="Tb", unit="°C", value=100.0),
        PropertyValue(id=3, name="Density", symbol="ρ", unit="g/cm³", value=1.0),
        PropertyValue(id=4, name="Heat Capacity", symbol="Cp", unit="J/mol·K", value=75.3),
    ]


# --- Run app ---
def main():
    app = QApplication(sys.argv)
    props = sample_properties()
    popup = PropertiesPopup(props)
    popup.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()


# python -m views.qwidget_properties