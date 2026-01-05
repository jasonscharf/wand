from pydantic import BaseModel

class ConnectionModel(BaseModel):
    source_component: str
    source_port: str
    target_component: str
    target_port: str
