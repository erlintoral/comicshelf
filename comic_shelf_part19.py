# === Stage 19: История изменений ===
# Project: ComicShelf
from __future__ import annotations

import datetime
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class IssueChange:
    """Одно событие изменения выпуска: что и когда."""

    date: datetime.date
    field_name: str
    old_value: Optional[str] = None
    new_value: Optional[str] = None


@dataclass
class Issue:
    """Выпуск комикса с историей изменений."""

    title: str
    number: int
    publisher: str
    status: str
    changes: List[IssueChange] = field(default_factory=list)

    def change(self, field_name: str, old_value: Optional[str], new_value: Optional[str]) -> None:
        """Зафиксировать изменение поля с текущей датой."""
        self.changes.append(
            IssueChange(
                date=datetime.date.today(),
                field_name=field_name,
                old_value=old_value,
                new_value=new_value,
            )
        )

    def changes_for(self, field_name: str) -> List[IssueChange]:
        """История изменений для конкретного поля."""
        return [c for c in self.changes if c.field_name == field_name]

    def latest_value(self, field_name: str) -> Optional[str]:
        """Текущее значение поля по последней записи в истории."""
        matches = self.changes_for(field_name)
        if not matches:
            return None
        return matches[-1].new_value

    def summarize(self) -> str:
        """Краткое описание всей истории изменений."""
        if not self.changes:
            return "Без изменений"
        lines = [f"{field_name}: {old_value} -> {new_value}" for c in self.changes]
        return f"{len(self.changes)} изменений: {lines}"


class ComicShelf:
    """Коллекция серий с выпусками и их историями изменений."""

    def __init__(self) -> None:
        self.series: List[Issue] = []
        self.series_by_title: dict[str, List[Issue]] = {}

    def add_issue(self, title: str, number: int, publisher: str, status: str) -> Issue:
        issue = Issue(title=title, number=number, publisher=publisher, status=status)
        self.series.append(issue)
        self.series_by_title.setdefault(title, []).append(issue)
        return issue

    def get_issue(self, title: str, number: int) -> Optional[Issue]:
        for issue in self.series_by_title.get(title, []):
            if issue.number == number:
                return issue
        return None

    def log_change(self, title: str, number: int, field_name: str, old_value, new_value) -> None:
        issue = self.get_issue(title, number)
        if issue is not None:
            issue.change(field_name, old_value, new_value)
