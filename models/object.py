from pydantic import BaseModel

class StoryObject(BaseModel):
    name: str
    owner: str | None = None
    location: str | None = None