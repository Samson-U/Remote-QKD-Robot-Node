from pydantic import BaseModel
from typing import Dict

class RegisterNode(BaseModel):
    node_id: str
    node_type: str
    location: Dict
    key_buffer_size: int

class NodeStatus(BaseModel):
    node_id: str
    location: Dict
    available_keys: int

class SessionRequest(BaseModel):
    source: str
    destination: str
    required_keys: int
