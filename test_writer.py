from agents.writer import WriterAgent
from memory.ontology import OntologyMemory

memory = OntologyMemory()

writer = WriterAgent()

scene = writer.write_scene(

    {
        "scene": 1,
        "goal": "Герой находит странное письмо."
    },

    memory.get_context()

)

print(scene.scene_text)

print(scene.events)