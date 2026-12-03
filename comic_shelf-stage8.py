# === Stage 8: Фильтрация записей ===
# Project: ComicShelf
import bisect
from datetime import date


def parse_issue_number(issue_number):
    """Преобразует строку номера в нормализованную числовую форму для сравнения.

    Оставляет числа как есть, преобразует 'vol. 3' в 3 и '3.5' в 3.5.
    Возвращает None, если номер не содержит числовой части.
    """
    if not isinstance(issue_number, str):
        return issue_number
    cleaned = issue_number.strip()
    for token in cleaned.split():
        token = token.strip(".,;:()")
        if token.isdigit():
            return int(token)
        try:
            return float(token)
        except ValueError:
            continue
    return None


def filter_issues_by_number(issues, number, exact=False):
    """Фильтрует выпуски по значению поля номер.

    Если exact равно True, номер должен совпадать точно.
    Иначе подбираются выпуски с номером не больше заданного.
    Возвращает новый список подходящих записей.
    """
    number = parse_issue_number(number)
    if number is None:
        return list(issues)
    result = []
    for issue in issues:
        parsed = parse_issue_number(issue.get("number"))
        if parsed is None:
            continue
        if exact:
            if parsed == number:
                result.append(issue)
        elif parsed <= number:
            result.append(issue)
    return result


def filter_issues_by_date_range(issues, start=None, end=None):
    """Фильтрует выпуски по диапазону дат публикации.

    start и end — объекты date. Если диапазон задан частично,
    применяется соответствующая граница. Если диапазон пустой,
    список остаётся без изменений.
    Returns: новый список подходящих записей.
    """
    start = None if start is None else date.fromisoformat(start)
    end = None if end is None else date.fromisoformat(end)
    if start is None and end is None:
        return list(issues)
    result = []
    for issue in issues:
        raw = issue.get("date")
        if raw is None:
            continue
        try:
            pub_date = date.fromisoformat(raw)
        except (ValueError, TypeError):
            continue
        if start is not None and pub_date < start:
            continue
        if end is not None and pub_date > end:
            continue
        result.append(issue)
    return result


def sort_issues_by_number(issues, reverse=False):
    """Сортирует выпуски по номеру в числовом порядке.

    Выпуски без числового номера ставятся в конец списка.
    reverse разворачивает порядок возрастания.
    """
    def sort_key(issue):
        parsed = parse_issue_number(issue.get("number"))
        return (parsed is None, parsed if parsed is not None else float("inf"))
    return sorted(issues, key=sort_key, reverse=reverse)
