from orchestrator import StoryOrchestrator


def main():

    idea = input("Введите идею рассказа:\n> ")

    orchestrator = StoryOrchestrator()

    story = orchestrator.generate(idea)

    print("\n\n====================")
    print("ГОТОВЫЙ РАССКАЗ")
    print("====================\n")

    print(story)


if __name__ == "__main__":
    main()