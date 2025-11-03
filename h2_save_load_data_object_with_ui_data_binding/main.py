"""
Description:

This is a PySide6 GUI application that demonstrates the Model-View-Controller (MVC) pattern
with Pydantic models. The application allows users to manage chemical compound information.

Key Features:

1. **Model (Data Layer)**
   - Uses Pydantic `BaseModel` for type-safe chemical data.
   - `ChemicalCompound` includes fields like name, formula, molecular weight, phase, and colorless status.
   - Supports serialization to and from JSON for saving/loading compounds.
   - `ChemicalElement` can store individual elements and their fractions within a compound.

2. **View (UI Layer)**
   - Built with PySide6 widgets.
   - Displays input fields for name, formula, molecular weight, phase, colorless status, and creation date.
   - Includes buttons to save, load, or load an example compound.
   - Automatically updates the UI when a model is loaded.

3. **Controller (Logic Layer)**
   - Handles synchronization between the model and the view.
   - Responds to user actions such as saving, loading, and loading examples.
   - Validates and constructs the `ChemicalCompound` model from UI inputs.
   - Provides error handling with message dialogs.

4. **MVC Benefits**
   - Separation of concerns: Model, View, and Controller are independent.
   - Easy to extend, test, and maintain.
   - Supports reusability of models and views.

5. **Usage**
   - Run the script to launch the GUI.
   - Enter compound details or load an example.
   - Save and load compounds as JSON files.
"""


# --- Models / Entities ---
from __future__ import annotations
from pydantic import BaseModel, Field, field_validator
from typing import Optional, List
from enum import Enum
from datetime import datetime
import json


class Phase(str, Enum):
    SOLID = "solid"
    LIQUID = "liquid"
    GAS = "gas"


class ChemicalElement(BaseModel):
    symbol: str
    atomic_number: int
    fraction: float


class ChemicalCompound(BaseModel):
    name: str = Field(..., description="Common or IUPAC name")
    formula: str = Field(..., description="Molecular formula, e.g. H2O, C6H6")
    molecular_weight: float = Field(..., gt=0)
    phase: Optional[Phase] = None
    density: Optional[float] = None
    colorless: Optional[bool] = None
    elements: Optional[List[ChemicalElement]] = None
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)

    @field_validator("formula")
    def validate_formula(cls, v):
        if not any(c.isalpha() for c in v):
            raise ValueError("Formula must contain letters (chemical symbols)")
        return v


# --- Model Wrapper ---
class MainModel:
    """Wrapper that handles the ChemicalCompound object and JSON persistence."""

    def __init__(self):
        self.compound: Optional[ChemicalCompound] = None

    def to_json(self, path: str):
        if self.compound:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(self.compound.model_dump(), f, indent=2, default=str)
            print(f"✅ Saved to {path}")

    def from_json(self, path: str):
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.compound = ChemicalCompound(**data)
        print(f"✅ Loaded from {path}")
        return self.compound


# --- Controller ---
from PySide6.QtWidgets import QFileDialog, QMessageBox


class MainController:
    """Handles syncing between the Pydantic model and the UI view."""

    def __init__(self, model, view):
        self.model = model
        self.view = view

        # Connect signals
        self.view.save_btn.clicked.connect(self.save_data)
        self.view.load_btn.clicked.connect(self.load_data)
        self.view.example_btn.clicked.connect(self.load_example)

    def save_data(self):
        try:
            # Build model from UI
            compound = ChemicalCompound(
                name=self.view.name_edit.text().strip(),
                formula=self.view.formula_edit.text().strip(),
                molecular_weight=self.view.molecular_weight.value(),
                phase=Phase(self.view.phase.currentText()),
                colorless=self.view.colorless.isChecked(),
                created_at=self.view.created_at.date().toPython(),
            )

            self.model.compound = compound

            # Ask file name
            file_path, _ = QFileDialog.getSaveFileName(
                self.view, "Save Compound", "compound.json", "JSON Files (*.json)"
            )
            if file_path:
                self.model.to_json(file_path)

        except Exception as e:
            QMessageBox.critical(self.view, "Error", f"Failed to save: {e}")

    def load_data(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self.view, "Load Compound", "", "JSON Files (*.json)"
        )
        if not file_path:
            return

        try:
            compound = self.model.from_json(file_path)
            self.view.update_ui_from_model(compound)
        except Exception as e:
            QMessageBox.critical(self.view, "Error", f"Failed to load: {e}")

    def load_example(self):
        """Load example compound (water)"""
        compound = ChemicalCompound(
            name="Water",
            formula="H2O",
            molecular_weight=18.015,
            phase=Phase.LIQUID,
            colorless=True,
        )
        self.model.compound = compound
        self.view.update_ui_from_model(compound)
        print("💧 Example loaded into UI")


# --- View ---
from PySide6.QtWidgets import (
    QWidget, QFormLayout, QLineEdit, QPushButton, QComboBox,
    QSpinBox, QDateEdit, QCheckBox, QHBoxLayout, QVBoxLayout,
    QLabel, QFrame, QApplication
)
from PySide6.QtCore import Qt, QDate
from PySide6.QtGui import QFont


class MainView(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Chemical Compound Information")
        self.resize(800, 600)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        title = QLabel("Chemical Compound Information")
        title.setFont(QFont("Segoe UI", 18, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)
        layout.addWidget(line)

        form = QFormLayout()
        form.setLabelAlignment(Qt.AlignRight)
        form.setVerticalSpacing(12)

        self.name_edit = QLineEdit()
        form.addRow("Name:", self.name_edit)

        self.formula_edit = QLineEdit()
        form.addRow("Formula:", self.formula_edit)

        self.molecular_weight = QSpinBox()
        self.molecular_weight.setRange(1, 1000)
        self.molecular_weight.setSuffix(" g/mol")
        form.addRow("Molecular Weight:", self.molecular_weight)

        self.phase = QComboBox()
        self.phase.addItems([p.value for p in Phase])
        form.addRow("Phase:", self.phase)

        self.colorless = QCheckBox("Colorless")
        form.addRow("", self.colorless)

        self.created_at = QDateEdit()
        self.created_at.setCalendarPopup(True)
        self.created_at.setDisplayFormat("yyyy-MM-dd")
        self.created_at.setDate(QDate.currentDate())
        form.addRow("Created At:", self.created_at)

        layout.addLayout(form)
        layout.addStretch()

        button_layout = QHBoxLayout()
        button_layout.addStretch()

        self.save_btn = QPushButton("Save")
        self.save_btn.setMinimumWidth(120)

        self.load_btn = QPushButton("Load")
        self.load_btn.setMinimumWidth(120)

        self.example_btn = QPushButton("Example")
        self.example_btn.setMinimumWidth(120)

        for btn in [self.save_btn, self.load_btn, self.example_btn]:
            button_layout.addWidget(btn)
            button_layout.addSpacing(10)

        button_layout.addStretch()
        layout.addLayout(button_layout)

    # --- Sync UI <-> Model ---
    def update_ui_from_model(self, compound: ChemicalCompound):
        """Fill form fields from a ChemicalCompound object."""
        self.name_edit.setText(compound.name)
        self.formula_edit.setText(compound.formula)
        self.molecular_weight.setValue(int(compound.molecular_weight))
        if compound.phase:
            idx = self.phase.findText(compound.phase.value)
            if idx >= 0:
                self.phase.setCurrentIndex(idx)
        self.colorless.setChecked(bool(compound.colorless))
        if compound.created_at:
            self.created_at.setDate(QDate(compound.created_at.year, compound.created_at.month, compound.created_at.day))


# --- Entry Point ---
import sys


def main():
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 14))

    model = MainModel()
    view = MainView()
    controller = MainController(model, view)

    view.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
