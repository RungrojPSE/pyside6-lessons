
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QMdiArea, QWidget, QMdiSubWindow, QVBoxLayout, QTableWidget, QTableWidgetItem,
    QLabel, QPushButton, QHBoxLayout, QMessageBox
)
from PySide6.QtCore import Qt, Signal
import sys

from entities.compounds_ent import ChemicalIdentity, PropertyValue
from entities.context_ent import Context, CompoundSelection
from views.qwidget_properties import PropertiesPopup
from typing import Optional, List


class CompoundsView(QMdiSubWindow):
    # Signal emitted when a compound is selected
    compound_selected = Signal(ChemicalIdentity)
    
    def __init__(self, identities: List[ChemicalIdentity], context: Optional[Context] = None, model=None):
        super().__init__()
        self.setWindowTitle("Chemical Identities")
        self.setAttribute(Qt.WA_DeleteOnClose)
        self.identities = identities
        self.context = context or Context()
        self.model = model  # Reference to main model for database queries
        
        container = QWidget()
        layout = QVBoxLayout(container)

        # Table setup
        self.table = QTableWidget()
        self.table.setColumnCount(7)  # Added 2 columns for buttons
        self.table.setHorizontalHeaderLabels([
            "ID", "Name", "Formula", "CAS Number", "SMILES", "Select", "Properties"
        ])
        self.table.setRowCount(len(identities))

        # Fill table
        for row, chem in enumerate(identities):
            self.table.setItem(row, 0, QTableWidgetItem(str(chem.id) if chem.id is not None else ""))
            self.table.setItem(row, 1, QTableWidgetItem(chem.name))
            self.table.setItem(row, 2, QTableWidgetItem(chem.formula))
            self.table.setItem(row, 3, QTableWidgetItem(chem.cas_number or ""))
            self.table.setItem(row, 4, QTableWidgetItem(chem.smiles or ""))
            
            # Select button
            select_btn = QPushButton("Select")
            select_btn.clicked.connect(lambda checked, r=row: self.select_compound(r))
            self.table.setCellWidget(row, 5, select_btn)
            
            # Properties button
            props_btn = QPushButton("View Props")
            props_btn.clicked.connect(lambda checked, r=row: self.view_properties(r))
            self.table.setCellWidget(row, 6, props_btn)

        # Resize columns to content
        self.table.resizeColumnsToContents()

        # Status label
        self.status_label = QLabel("No compounds selected")

        layout.addWidget(QLabel("<b>Chemical Identities</b>"))
        layout.addWidget(self.table)
        layout.addWidget(self.status_label)

        # --- Selected compounds table ---
        sel_label = QLabel("<b>Selected Compounds</b>")
        self.selected_table = QTableWidget()
        self.selected_table.setColumnCount(4)
        self.selected_table.setHorizontalHeaderLabels(["Name", "Formula", "Properties", "Remove"])
        self.selected_table.setRowCount(0)
        self.selected_table.setSelectionBehavior(QTableWidget.SelectRows)
        layout.addWidget(sel_label)
        layout.addWidget(self.selected_table)

        self.setWidget(container)
        self.update_status()

    def select_compound(self, row):
        """Select a compound and add it to the context"""
        if row < len(self.identities):
            compound = self.identities[row]
            
            # Check if compound is already selected
            for selection in self.context.compound_selection:
                if selection.compound.id == compound.id:
                    QMessageBox.information(self, "Info", f"Compound '{compound.name}' is already selected")
                    return
            
            # Add to context
            selection = CompoundSelection(compound=compound)
            self.context.compound_selection.append(selection)
            
            # Emit signal
            self.compound_selected.emit(compound)
            
            # Update status
            self.update_status()
            self.refresh_selected_table()

            QMessageBox.information(self, "Success", f"Selected compound: {compound.name}")

    def view_properties(self, row):
        """View properties for a compound"""
        if row < len(self.identities):
            compound = self.identities[row]
            
            # Get properties from database if model is available
            if self.model and compound.id:
                try:
                    compound_props = self.model.get_compound_properties(compound.id)
                    property_defs = self.model.get_properties()
                    
                    # Convert to PropertyValue objects for display
                    properties = []
                    for cp in compound_props:
                        # Find the property definition
                        prop_def = next((pd for pd in property_defs if pd.id == cp.property_id), None)
                        if prop_def:
                            properties.append(PropertyValue(
                                id=cp.id,
                                name=prop_def.name,
                                symbol=prop_def.symbol,
                                unit=prop_def.unit,
                                value=cp.value
                            ))
                except Exception as e:
                    print(f"Error loading properties from database: {e}")
                    properties = self.get_sample_properties_for_compound(compound)
            else:
                # Fallback to sample properties
                properties = self.get_sample_properties_for_compound(compound)
            
            # Show properties popup as separate window
            self.properties_popup = PropertiesPopup(properties)
            self.properties_popup.setWindowTitle(f"Properties for {compound.name}")
            self.properties_popup.setWindowFlags(Qt.Window)  # Make it a separate window
            self.properties_popup.setAttribute(Qt.WA_DeleteOnClose)
            self.properties_popup.show()
            self.properties_popup.raise_()
            self.properties_popup.activateWindow()

    def get_sample_properties_for_compound(self, compound: ChemicalIdentity) -> List[PropertyValue]:
        """Generate sample properties for a compound (in real app, this would query a database)"""
        # Sample property values based on compound
        if compound.name == "Water":
            return [
                PropertyValue(id=1, name="Molecular Weight", symbol="Mw", unit="g/mol", value=18.015),
                PropertyValue(id=2, name="Boiling Point", symbol="Tb", unit="°C", value=100.0),
                PropertyValue(id=3, name="Density", symbol="ρ", unit="g/cm³", value=1.0),
                PropertyValue(id=4, name="Heat Capacity", symbol="Cp", unit="J/mol·K", value=75.3),
            ]
        elif compound.name == "Ethanol":
            return [
                PropertyValue(id=1, name="Molecular Weight", symbol="Mw", unit="g/mol", value=46.068),
                PropertyValue(id=2, name="Boiling Point", symbol="Tb", unit="°C", value=78.37),
                PropertyValue(id=3, name="Density", symbol="ρ", unit="g/cm³", value=0.789),
                PropertyValue(id=4, name="Heat Capacity", symbol="Cp", unit="J/mol·K", value=112.3),
            ]
        else:
            return [
                PropertyValue(id=1, name="Molecular Weight", symbol="Mw", unit="g/mol", value=0.0),
                PropertyValue(id=2, name="Boiling Point", symbol="Tb", unit="°C", value=0.0),
                PropertyValue(id=3, name="Density", symbol="ρ", unit="g/cm³", value=0.0),
                PropertyValue(id=4, name="Heat Capacity", symbol="Cp", unit="J/mol·K", value=0.0),
            ]

    def update_status(self):
        """Update the status label with selected compounds"""
        count = len(self.context.compound_selection)
        if count == 0:
            self.status_label.setText("No compounds selected")
        else:
            names = [sel.compound.name for sel in self.context.compound_selection]
            self.status_label.setText(f"Selected: {', '.join(names)}")

    def refresh_selected_table(self):
        """Refresh the selected compounds table from context"""
        sels = self.context.compound_selection
        self.selected_table.setRowCount(len(sels))
        for r, sel in enumerate(sels):
            comp = sel.compound
            self.selected_table.setItem(r, 0, QTableWidgetItem(comp.name))
            self.selected_table.setItem(r, 1, QTableWidgetItem(comp.formula or ""))

            # Properties button
            props_btn = QPushButton("View Props")
            props_btn.clicked.connect(lambda checked, rr=r: self._selected_view_properties(rr))
            self.selected_table.setCellWidget(r, 2, props_btn)

            # Remove button
            rem_btn = QPushButton("Remove")
            rem_btn.clicked.connect(lambda checked, rr=r: self._remove_selected(rr))
            self.selected_table.setCellWidget(r, 3, rem_btn)

        self.selected_table.resizeColumnsToContents()

    def _selected_view_properties(self, row):
        if row < len(self.context.compound_selection):
            compound = self.context.compound_selection[row].compound
            
            # Get properties from database if model is available
            if self.model and compound.id:
                try:
                    compound_props = self.model.get_compound_properties(compound.id)
                    property_defs = self.model.get_properties()
                    
                    # Convert to PropertyValue objects for display
                    properties = []
                    for cp in compound_props:
                        # Find the property definition
                        prop_def = next((pd for pd in property_defs if pd.id == cp.property_id), None)
                        if prop_def:
                            properties.append(PropertyValue(
                                id=cp.id,
                                name=prop_def.name,
                                symbol=prop_def.symbol,
                                unit=prop_def.unit,
                                value=cp.value
                            ))
                except Exception as e:
                    print(f"Error loading properties from database: {e}")
                    properties = self.get_sample_properties_for_compound(compound)
            else:
                # Fallback to sample properties
                properties = self.get_sample_properties_for_compound(compound)
            
            # Show properties popup as separate window
            self.properties_popup = PropertiesPopup(properties)
            self.properties_popup.setWindowTitle(f"Properties for {compound.name}")
            self.properties_popup.setWindowFlags(Qt.Window)  # Make it a separate window
            self.properties_popup.setAttribute(Qt.WA_DeleteOnClose)
            self.properties_popup.show()
            self.properties_popup.raise_()
            self.properties_popup.activateWindow()

    def _remove_selected(self, row):
        if row < len(self.context.compound_selection):
            comp = self.context.compound_selection[row].compound
            del self.context.compound_selection[row]
            self.update_status()
            self.refresh_selected_table()
            QMessageBox.information(self, "Removed", f"Removed selection: {comp.name}")


# --- Sample data for testing ---
def sample_identities() -> List[ChemicalIdentity]:
    return [
        ChemicalIdentity(id=1, name="Water", formula="H2O", cas_number="7732-18-5", smiles="O"),
        ChemicalIdentity(id=2, name="Ethanol", formula="C2H6O", cas_number="64-17-5", smiles="CCO"),
        ChemicalIdentity(id=3, name="Carbon Dioxide", formula="CO2", cas_number="124-38-9", smiles="O=C=O"),
        ChemicalIdentity(id=4, name="Methane", formula="CH4", cas_number="74-82-8", smiles="C"),
    ]


if __name__ == "__main__":
    app = QApplication([])
    main_win = QMainWindow()
    mdi_area = QMdiArea()
    main_win.setCentralWidget(mdi_area)

    compounds = sample_identities()
    sub_win = CompoundsView(compounds)

    sub_win.setWindowFlags(Qt.FramelessWindowHint)
    mdi_area.addSubWindow(sub_win)
    sub_win.showMaximized()

    main_win.show()
    app.exec()
    

# python -m views.qmdisubwindow_compounds
