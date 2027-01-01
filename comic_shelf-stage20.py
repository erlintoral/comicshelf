# === Stage 20: Просмотр истории ===
# Project: ComicShelf
from datetime import date


def format_volume_issue(volume_title, issue_number, publisher, status):
    if status == "актуален":
        return f"{volume_title} #{issue_number} ({publisher})"
    if status == "пропущен":
        return f"{volume_title} #{issue_number} — пропущен"
    if status == "отменён":
        return f"{volume_title} #{issue_number} ({publisher}) — отменён"
    if status == "завершён":
        return f"{volume_title} #{issue_number} ({publisher}) — завершён"
    return f"{volume_title} #{issue_number} ({publisher}) — {status}"


def format_issue_history(issue_title, issue_number, publisher, status,
                         release_date, first_seen, last_seen):
    lines = []
    lines.append(format_volume_issue(issue_title, issue_number,
                                     publisher, status))
    if release_date:
        lines.append(f"Вышел: {release_date}")
    if first_seen:
        lines.append(f"Добавлен: {first_seen}")
    if last_seen:
        lines.append(f"Обновлён: {last_seen}")
    return "\n".join(lines)


def compact_issue_view(issue):
    title = issue.get("title")
    number = issue.get("number")
    publisher = issue.get("publisher")
    status = issue.get("status")
    release_date = issue.get("release_date")
    first_seen = issue.get("first_seen")
    last_seen = issue.get("last_seen")
    return format_issue_history(
        title, number, publisher, status,
        release_date, first_seen, last_seen)


def render_issue_history(issue):
    return compact_issue_view(issue)


if __name__ == "__main__":
    sample = {
        "title": "Watchmen",
        "number": "1",
        "publisher": "DC Comics",
        "status": "завершён",
        "release_date": "1986-10-01",
        "first_seen": date(2012, 3, 15),
        "last_seen": date(2023, 8, 22),
    }
    print(render_issue_history(sample))
