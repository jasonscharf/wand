from typing import List, Dict, Any
from pydantic import BaseModel

class ComponentModel(BaseModel):
    id: str
    type: str
    config: Dict[str, Any] = {}
    children: List['ComponentModel'] = []

# Handle recursive models
ComponentModel.model_rebuild()
