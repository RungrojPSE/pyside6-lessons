from typing import Optional, List, Any
from pydantic import BaseModel, Field

class NavigationNode(BaseModel):
    """Navigation node for the application tree."""
    model_config = {'arbitrary_types_allowed': True}
    
    id: str = Field(..., description="id to get data")
    title: str = Field(..., description="Display title")
    icon: Optional[str] = Field(None, description="Icon file")
    view: Optional[Any] = Field(None, description="Form class name")
    children: List['NavigationNode'] = Field(default_factory=list, description="Child nodes")

# Update forward references
NavigationNode.model_rebuild()
