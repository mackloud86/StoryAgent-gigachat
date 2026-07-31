from pathlib import Path
from models.scene import Scene

from agents.architect import ArchitectAgent
from agents.writer import WriterAgent
from agents.critic import CriticAgent

from memory.ontology import OntologyMemory
from memory.parser import MemoryParser

from config import MAX_SCENE_RETRIES


class StoryOrchestrator:

    def __init__(self):

        self.architect = ArchitectAgent()
        self.writer = WriterAgent()
        self.critic = CriticAgent()

        self.memory = OntologyMemory()
        self.parser = MemoryParser(self.memory)


    def generate(self, idea: str):

        print("\nСоздание плана...\n")

        plan = self.architect.create_plan(idea)

        print(f"Название: {plan.title}")
        print(f"Жанр: {plan.genre}")
        print()

        story = []

        previous_scene = ""

        for scene in plan.outline:

            print("=" * 60)
            print(f"Сцена {scene['scene']}")
            print("=" * 60)

            context = self.memory.get_context()

            accepted = False

            critic_comment = ""

            draft = None

            for attempt in range(MAX_SCENE_RETRIES):

                scene_text = self.writer.write_scene(
                    scene_plan=scene,
                    context=context,
                    previous_scene=previous_scene,
                    critic_comment=critic_comment
                )

                draft = Scene(
                    scene_text=scene_text,
                    events=[
                        scene.get("action", ""),
                        scene.get("consequence", "")
                    ]
                )

                review = self.critic.review(
                    scene,
                    context,
                    draft.scene_text
                )

                print(
                    f"Попытка {attempt + 1} | "
                    f"Оценка {review.score}/10"
                )

                if review.approved:

                    print("✓ Сцена принята\n")

                    accepted = True

                    break

                critic_comment = review.comment

                print("Замечание критика:")

                print(review.comment)

                print()

            if draft is None:
                continue

            story.append(draft.scene_text)

            previous_scene = draft.scene_text

            self.parser.update(
                scene["scene"],
                draft.events
            )

            self.memory.save()

            if not accepted:
                print("Сцена принята после последней попытки.\n")

        story_text = "\n\n".join(story)

        self.save_story(
            plan.title,
            story_text
        )

        return story_text


    @staticmethod
    def save_story(title: str, text: str):

        folder = Path("data/stories")

        folder.mkdir(
            parents=True,
            exist_ok=True
        )

        filename = title.replace(" ", "_") + ".txt"

        path = folder / filename

        with open(
            path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(text)

        print(f"\nРассказ сохранён:\n{path}")