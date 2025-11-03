from entities.compounds_ent import (
    ChemicalIdentity,
    PropertyDefinition,
    CompoundProperty
)

from pydantic import BaseModel, Field
from typing import List, Optional

class CompoundSelection(BaseModel):
    """
    Data context for a selected compound, including its properties and property definitions.
    """
    compound: ChemicalIdentity
    properties: List[CompoundProperty] = Field(default_factory=list)

class Context(BaseModel):
    """
    Data context for a selected compound, including its properties and property definitions.
    """
    compound_selection: List[CompoundSelection] = Field(default_factory=list)
    property_definitions: Optional[List[PropertyDefinition]] = None

