import json
from pathlib import Path

from models.character import Character
from models.location import Location
from models.object import StoryObject
from models.event import Event


class OntologyMemory:
    """
    Онтологическая память рассказа.

    Хранит:
    - персонажей
    - локации
    - предметы
    - события
    - историю изменений персонажей
    """

    def __init__(self):
        self.characters: dict[str, Character] = {}
        self.locations: dict[str, Location] = {}
        self.objects: dict[str, StoryObject] = {}
        self.events: list[Event] = []

    # ----------------------------
    # Добавление сущностей
    # ----------------------------

    def add_character(self, character: Character):
        self.characters[character.name] = character

    def add_location(self, location: Location):
        self.locations[location.name] = location

    def add_object(self, obj: StoryObject):
        self.objects[obj.name] = obj

    def add_event(self, event: Event):
        self.events.append(event)

    # ----------------------------
    # Изменение персонажа
    # ----------------------------

    def update_character(
        self,
        name: str,
        field: str,
        value,
        scene: int
    ):
        if name not in self.characters:
            raise ValueError(f"Персонаж '{name}' не найден.")

        character = self.characters[name]

        old_value = getattr(character, field)

        setattr(character, field, value)

        character.history.append(
            {
                "scene": scene,
                "field": field,
                "old": old_value,
                "new": value
            }
        )

    # ----------------------------
    # Контекст для WriterAgent
    # ----------------------------

    def get_context(self):

        return {
            "characters": {
                name: {
                    "location": character.current_location,
                    "emotion": character.current_emotion,
                    "inventory": character.inventory,
                }
                for name, character in self.characters.items()
            },

            "locations": list(self.locations.keys()),

            "objects": list(self.objects.keys()),

            "recent_events": [
                {
                    "scene": event.scene,
                    "description": event.description
                }
                for event in self.events[-5:]
            ]
        }

    # ----------------------------
    # Сохранение
    # ----------------------------

    def save(self, path="data/ontology.json"):
        data = {
            "characters": {
                name: character.model_dump()
                for name, character in self.characters.items()
            },
            "locations": {
                name: location.model_dump()
                for name, location in self.locations.items()
            },
            "objects": {
                name: obj.model_dump()
                for name, obj in self.objects.items()
            },
            "events": [
                event.model_dump()
                for event in self.events
            ]
        }

        Path(path).parent.mkdir(parents=True, exist_ok=True)

        with open(path, "w", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                ensure_ascii=False,
                indent=4
            )

    # ----------------------------
    # Загрузка
    # ----------------------------

    def load(self, path="data/ontology.json"):
        file = Path(path)

        if not file.exists():
            return

        with open(file, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.characters = {
            name: Character(**value)
            for name, value in data.get("characters", {}).items()
        }

        self.locations = {
            name: Location(**value)
            for name, value in data.get("locations", {}).items()
        }

        self.objects = {
            name: StoryObject(**value)
            for name, value in data.get("objects", {}).items()
        }

        self.events = [
            Event(**event)
            for event in data.get("events", [])
        ]