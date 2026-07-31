import json

from agents.base import BaseAgent

from models.review import Review

from utils.json_parser import extract_json


class CriticAgent(BaseAgent):

    def __init__(self):

        super().__init__("prompts/critic.txt")

    def review(
        self,
        scene_plan: dict,
        context: dict,
        scene_text: str
    ) -> Review:

        prompt = f"""

План сцены

{json.dumps(scene_plan, ensure_ascii=False)}

Контекст

{json.dumps(context, ensure_ascii=False)}

Сцена

{scene_text}

"""

        response = self.run(prompt)

        data = extract_json(response)

        return Review(**data)