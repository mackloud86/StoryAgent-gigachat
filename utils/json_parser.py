import json
import re


def extract_json(text: str):
    text = text.strip()

    # Убираем markdown-обертку
    text = re.sub(r"^```json\s*", "", text)
    text = re.sub(r"^```\s*", "", text)
    text = re.sub(r"\s*```$", "", text)

    # Находим начало JSON
    start = text.find("{")

    if start == -1:
        raise ValueError("JSON не найден в ответе модели.")

    # Находим конец JSON
    depth = 0
    in_string = False
    escape = False
    end = -1

    for i in range(start, len(text)):

        char = text[i]

        if escape:
            escape = False
            continue

        if char == "\\" and in_string:
            escape = True
            continue

        if char == '"':
            in_string = not in_string
            continue

        if not in_string:

            if char == "{":
                depth += 1

            elif char == "}":
                depth -= 1

                if depth == 0:
                    end = i
                    break

    if end == -1:
        raise ValueError("Не найден конец JSON.")

    json_str = text[start:end + 1]

    # 1. Обычный JSON
    try:
        return json.loads(json_str, strict=False)

    except json.JSONDecodeError:
        pass

    # 2. Убираем trailing commas
    # {"a": 1,} -> {"a": 1}
    # [1, 2,] -> [1, 2]
    fixed = re.sub(
        r",(\s*[}\]])",
        r"\1",
        json_str
    )

    try:
        return json.loads(fixed, strict=False)

    except json.JSONDecodeError as error:

        print("\nОшибка JSON:")
        print(error)

        print("\nОтвет модели:")
        print(text)

        raise ValueError(
            "GigaChat вернул некорректный JSON."
        )