import json

from agents.base import BaseAgent
from models.story_plan import StoryPlan
from utils.json_parser import extract_json


class ArchitectAgent(BaseAgent):

    def __init__(self):
        super().__init__("prompts/architect.txt")

    def create_plan(self, idea: str) -> StoryPlan:
        response = self.run(idea)
        response = response.strip()

        if response.startswith("```"):
            response = response.replace("```json", "")
            response = response.replace("```", "")

        data = extract_json(response)
        return StoryPlan(**data)