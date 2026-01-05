from typing import List, Dict, Any
from pydantic import BaseModel
from wand.core.models.ComponentModel import ComponentModel
from wand.core.models.ConnectionModel import ConnectionModel

class AppModel(BaseModel):
    name: str
    components: List[ComponentModel]
    connections: List[ConnectionModel]
    config: Dict[str, Any] = {}
