from pydantic import BaseModel


class Review(BaseModel):
    approved: bool
    score: int
    comment: str