# === Stage 7: Генерация идентификаторов ===
# Project: ComicShelf
PREFIX = "cs"


def generate_unique_id(collection, base_name):
    """Генерация уникального идентификатора с префиксом проекта и проверкой коллизий.

    Формат идентификатора: {prefix}_{base_name}_{counter}.
    Counter увеличивается, пока не будет найдено свободное имя в collection.
    """
    counter = 1
    while True:
        candidate = f"{PREFIX}_{base_name}_{counter}"
        if candidate not in collection:
            return candidate
        counter += 1
