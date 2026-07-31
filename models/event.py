from pydantic import BaseModel


class Event(BaseModel):
    scene: int
    description: str