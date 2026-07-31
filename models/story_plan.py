from pydantic import BaseModel


class StoryPlan(BaseModel):
    title: str
    genre: str
    theme: str
    characters: list
    locations: list
    objects: list
    outline: list