
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QMdiArea, QWidget, QMdiSubWindow, QVBoxLayout, QTableWidget, QTableWidgetItem,
    QLabel, QPushButton, QHBoxLayout
)
from PySide6.QtCore import Qt
import sys

from entities.compounds_ent import PropertyDefinition
from typing import Optional, List


class PropertiesView(QMdiSubWindow):
    def __init__(self, properties: List[PropertyDefinition]):
        super().__init__()
        self.setWindowTitle("Problem definition")
        self.setAttribute(Qt.WA_DeleteOnClose)
        
        container = QWidget()
        layout = QVBoxLayout(container)

        # Table setup
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Name", "Symbol", "Unit", "Description"])
        self.table.setRowCount(len(properties))

        # Fill table with data
        for row, prop in enumerate(properties):
            self.table.setItem(row, 0, QTableWidgetItem(str(prop.id)))
            self.table.setItem(row, 1, QTableWidgetItem(prop.name))
            self.table.setItem(row, 2, QTableWidgetItem(prop.symbol))
            self.table.setItem(row, 3, QTableWidgetItem(prop.unit))
            self.table.setItem(row, 4, QTableWidgetItem(prop.description))

        # Resize columns to content
        self.table.resizeColumnsToContents()

        layout.addWidget(QLabel("<b>Chemical Property Definitions</b>"))
        layout.addWidget(self.table)

        self.setWidget(container)

# --- Create sample data ---
def sample_properties() -> List[PropertyDefinition]:
    return [
        PropertyDefinition(id=1, name="Molecular Weight", symbol="Mw", unit="g/mol", description="Average mass of a molecule."),
        PropertyDefinition(id=2, name="Boiling Point", symbol="Tb", unit="°C", description="Temperature at which liquid boils."),
        PropertyDefinition(id=3, name="Density", symbol="ρ", unit="g/cm³", description="Mass per unit volume."),
        PropertyDefinition(id=4, name="Heat Capacity", symbol="Cp", unit="J/mol·K", description="Amount of heat per mole per kelvin."),
    ]


if __name__ == "__main__":
    app = QApplication([])
    main_win = QMainWindow()
    mdi_area = QMdiArea()
    main_win.setCentralWidget(mdi_area)

    props = sample_properties()
    sub_win = PropertiesView(props)
    

    sub_win.setWindowFlags(Qt.FramelessWindowHint)
    mdi_area.addSubWindow(sub_win)
    sub_win.showMaximized()

    main_win.show()
    app.exec()
    

# python -m views.qmdisubwindow_properties
