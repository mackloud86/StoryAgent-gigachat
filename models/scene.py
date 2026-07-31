from pydantic import BaseModel


class Scene(BaseModel):
    scene_text: str
    events: list[str]