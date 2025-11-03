from entities.compounds_ent import (
    ChemicalIdentity,
    PropertyDefinition,
    CompoundProperty
)
from entities.context_ent import (
    CompoundSelection,
    Context
)
from utils.db import DatabaseManager
from repositories.compound_repo import CompoundRepo
from config import config

from typing import Optional, List, Dict
import json


class MainModel:
    """Wrapper that handles the ChemicalCompound object and JSON persistence."""

    def __init__(self):
        self.context: Context = Context()
        
        # Initialize database and repository
        self.db = DatabaseManager(config.DATABASE_PATH)
        self.compound_repo = CompoundRepo(self.db)
        
        # Create sample data if database is empty
        self.compound_repo.create_sample_data()

    def get_compounds(self) -> List[ChemicalIdentity]:
        """Get all compounds from database"""
        return self.compound_repo.get_compounds()

    def get_properties(self) -> List[PropertyDefinition]:
        """Get all property definitions from database"""
        return self.compound_repo.get_properties()

    def get_compound_properties(self, compound_id: int) -> List[CompoundProperty]:
        """Get properties for a specific compound"""
        return self.compound_repo.get_compound_property(compound_id)

    def to_json(self, path: str):
        """Save context to JSON file"""
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(self.context.model_dump(), f, indent=2, default=str)
            print(f"✅ Saved context to {path}")
        except Exception as e:
            print(f"❌ Failed to save: {e}")
            raise

    def from_json(self, path: str):
        """Load context from JSON file"""
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            self.context = Context(**data)
            print(f"✅ Loaded context from {path}")
            return self.context
        except Exception as e:
            print(f"❌ Failed to load: {e}")
            raise
