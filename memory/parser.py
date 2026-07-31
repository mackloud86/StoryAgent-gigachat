from models.event import Event


class MemoryParser:
    def __init__(self, memory):
        self.memory = memory

    def update(self, scene_number, events):
        for text in events:
            self.memory.add_event(
                Event(
                    scene=scene_number,
                    description=text
                )
            )