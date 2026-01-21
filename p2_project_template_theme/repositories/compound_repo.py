from utils.db import DatabaseManager
from entities.compounds_ent import (
    ChemicalIdentity,
    PropertyDefinition,
    CompoundProperty
)

from typing import List
from datetime import datetime, timedelta

class CompoundRepo:
    def __init__(self, db: DatabaseManager):
        self.db = db
        self.setup_tables()
        
    def setup_tables(self):
        """Create tables if they don't exist"""
        
        compounds_table = """
        CREATE TABLE IF NOT EXISTS compounds (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            formula TEXT NOT NULL,
            cas_number TEXT,
            smiles TEXT
        );
        """
        
        properties_table = """
        CREATE TABLE IF NOT EXISTS properties (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            symbol TEXT,
            unit TEXT,
            description TEXT
        );
        """
                
        compound_properties_table = """
        CREATE TABLE IF NOT EXISTS compound_properties (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            compound_id INTEGER NOT NULL,
            property_id INTEGER NOT NULL,
            value REAL NOT NULL,
            source TEXT,
            reference TEXT,
            FOREIGN KEY (compound_id) REFERENCES compounds(id),
            FOREIGN KEY (property_id) REFERENCES properties(id)
        );
        """
        
        self.db.execute_query(compounds_table)
        self.db.execute_query(properties_table)
        self.db.execute_query(compound_properties_table)

    def create_sample_data(self):
        # Check if data exists
        compounds = self.db.execute_query("SELECT COUNT(*) FROM compounds", fetchone=True)
        if compounds and compounds[0] > 0:
            return  # Data already exists

        # Insert sample compounds
        sample_compounds = [
            ("Water", "H2O", "7732-18-5", "O"),
            ("Ethanol", "C2H6O", "64-17-5", "CCO"),
            ("Sodium chloride", "NaCl", "7647-14-5", None),
        ]
        for name, formula, cas, smiles in sample_compounds:
            self.db.execute_query(
                "INSERT INTO compounds (name, formula, cas_number, smiles) VALUES (?, ?, ?, ?)",
                (name, formula, cas, smiles)
            )

        # Insert sample properties
        sample_properties = [
            ("Molar Mass", "M", "g/mol", "Molecular weight"),
            ("Boiling Point", "T_b", "°C", "Temperature at which substance boils"),
        ]
        for name, symbol, unit, desc in sample_properties:
            self.db.execute_query(
                "INSERT INTO properties (name, symbol, unit, description) VALUES (?, ?, ?, ?)",
                (name, symbol, unit, desc)
            )

        # Insert sample compound_properties
        # Get compound and property ids
        compounds = self.db.execute_query("SELECT id, name FROM compounds", fetchall=True)
        properties = self.db.execute_query("SELECT id, name FROM properties", fetchall=True)
        compound_map = {name: cid for cid, name in compounds}
        property_map = {name: pid for pid, name in properties}

        sample_values = [
            # (compound_name, property_name, value, source, reference)
            ("Water", "Molar Mass", 18.015, "CRC Handbook", "ISBN 978-1138561632"),
            ("Water", "Boiling Point", 100.0, "CRC Handbook", "ISBN 978-1138561632"),
            ("Ethanol", "Molar Mass", 46.07, "Wikipedia", None),
            ("Ethanol", "Boiling Point", 78.37, "Wikipedia", None),
            ("Sodium chloride", "Molar Mass", 58.44, "Wikipedia", None),
        ]
        for cname, pname, value, source, ref in sample_values:
            cid = compound_map.get(cname)
            pid = property_map.get(pname)
            if cid and pid:
                self.db.execute_query(
                    "INSERT INTO compound_properties (compound_id, property_id, value, source, reference) VALUES (?, ?, ?, ?, ?)",
                    (cid, pid, value, source, ref)
                )

    def get_compounds(self) -> List[ChemicalIdentity]:
        rows = self.db.execute_query("SELECT id, name, formula, cas_number, smiles FROM compounds", fetchall=True)
        return [ChemicalIdentity(id=row[0], name=row[1], formula=row[2], cas_number=row[3], smiles=row[4]) for row in rows]

    def get_properties(self) -> List[PropertyDefinition]:
        rows = self.db.execute_query("SELECT id, name, symbol, unit, description FROM properties", fetchall=True)
        return [PropertyDefinition(id=row[0], name=row[1], symbol=row[2], unit=row[3], description=row[4]) for row in rows]

    def get_compound_property(self, compound_id) -> List[PropertyDefinition]:
        rows = self.db.execute_query(
            """
            SELECT cp.id, cp.compound_id, cp.property_id, cp.value, cp.source, cp.reference
            FROM compound_properties cp
            WHERE cp.compound_id = ?
            """, (compound_id,), fetchall=True
        )
        return [CompoundProperty(id=row[0], compound_id=row[1], property_id=row[2], value=row[3], source=row[4], reference=row[5]) for row in rows]
    
    
