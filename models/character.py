from pydantic import BaseModel, Field
from typing import List, Dict, Any

class Character(BaseModel):
    name: str
    age: int | None = None
    profession: str | None = None
    traits: List[str] = Field(default_factory=list)
    current_location: str | None = None
    current_emotion: str = "neutral"
    inventory: List[str] = Field(default_factory=list)
    history: List[Dict[str, Any]] = Field(default_factory=list)