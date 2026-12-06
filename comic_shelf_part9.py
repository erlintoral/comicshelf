# === Stage 9: Сортировка записей ===
# Project: ComicShelf
from datetime import datetime


def _parse_date(value):
    if isinstance(value, datetime):
        return value
    if isinstance(value, str):
        for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%d-%m-%Y"):
            try:
                return datetime.strptime(value, fmt)
            except ValueError:
                continue
    return datetime.min


def sort_by_title(records, descending=False):
    return sorted(
        records,
        key=lambda record: (record.get("title", "").lower(), _parse_date(record.get("created")), record.get("title", "")),
        reverse=descending,
    )


def sort_by_created(records, descending=False):
    return sorted(
        records,
        key=lambda record: _parse_date(record.get("created")),
        reverse=descending,
    )


def sort_records(records, field="title", descending=False):
    if field == "created":
        return sort_by_created(records, descending=descending)
    return sort_by_title(records, descending=descending)
