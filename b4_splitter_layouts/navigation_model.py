from pydantic import BaseModel
from typing import List, Optional, Type
from PySide6.QtWidgets import QWidget


class Navigation(BaseModel):
    """Navigation model for mapping tree items to form classes"""
    name: str
    form_class: Optional[Type[QWidget]] = None
    children: List['Navigation'] = []
    
    class Config:
        # Allow arbitrary types (like QWidget classes)
        arbitrary_types_allowed = True
    
    def find_by_name(self, name: str) -> Optional['Navigation']:
        """Find navigation item by name recursively"""
        if self.name == name:
            return self
        
        for child in self.children:
            result = child.find_by_name(name)
            if result:
                return result
        
        return None
    
    def get_all_items(self) -> List['Navigation']:
        """Get all navigation items flattened"""
        items = [self]
        for child in self.children:
            items.extend(child.get_all_items())
        return items
    
    def has_form(self) -> bool:
        """Check if this navigation item has a form class"""
        return self.form_class is not None


# Update the model to allow self-referencing
Navigation.model_rebuild()