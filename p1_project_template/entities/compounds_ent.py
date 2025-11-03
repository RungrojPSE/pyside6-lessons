from pydantic import BaseModel, Field, field_validator
from typing import Optional, List, Dict
from enum import Enum

class ChemicalIdentity(BaseModel):
    id: Optional[int] = None
    name: str
    formula: str
    cas_number: Optional[str] = None
    smiles: Optional[str] = None

class PropertyDefinition(BaseModel):
    id: Optional[int] = None
    name: str
    symbol: Optional[str] = None
    unit: Optional[str] = None
    description: Optional[str] = None

class CompoundProperty(BaseModel):
    id: Optional[int] = None
    compound_id: int
    property_id: int
    value: float 
    source: Optional[str] = None
    reference: Optional[str] = None

class PropertyValue(BaseModel):
    id: Optional[int] = None
    name: str
    symbol: Optional[str] = None
    unit: Optional[str] = None
    value: float 
