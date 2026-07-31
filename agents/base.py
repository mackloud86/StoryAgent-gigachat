from pathlib import Path
from llm import LLM


class BaseAgent:
    def __init__(self, prompt_path: str):
        self.llm = LLM()
        prompt_file = Path(prompt_path)
        self.system_prompt = prompt_file.read_text(
            encoding="utf-8"
        )

    def run(self, task: str):
        return self.llm.ask(
            self.system_prompt,
            task
        )