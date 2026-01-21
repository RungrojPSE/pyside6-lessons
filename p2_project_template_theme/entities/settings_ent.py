from pydantic import BaseModel, Field, field_validator
from typing import Optional, List, Dict
from enum import Enum


class Theme(str, Enum):
    LIGHT = "light"
    DARK = "dark"
    SYSTEM = "system"


class FontConfig(BaseModel):
    """Font preferences for the UI."""
    family: str = Field(default="Segoe UI", description="Font family name")
    size: int = Field(default=10, description="Font size in points")

    @field_validator("size")
    def validate_font_size(cls, v):
        if v <= 0:
            raise ValueError("Font size must be greater than 0")
        return v


class AppPreferences(BaseModel):
    """User interface and behavior preferences."""
    theme: Theme = Field(default=Theme.SYSTEM)
    font: FontConfig = Field(default_factory=FontConfig)


class Settings(BaseModel):
    """Main application settings data object."""
    preferences: AppPreferences
    metadata: Optional[Dict[str, str]] = Field(default_factory=dict)

