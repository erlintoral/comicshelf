# === Stage 16: Массовое обновление ===
# Project: ComicShelf
from typing import List, Callable, Dict, Any, Optional


class ComicIssue:
    def __init__(self, title: str, issue_number: int, publisher: str, status: str = "unknown"):
        self.title = title
        self.issue_number = issue_number
        self.publisher = publisher
        self.status = status

    def __repr__(self):
        return f"ComicIssue(title={self.title!r}, issue_number={self.issue_number}, publisher={self.publisher!r}, status={self.status!r})"


class ComicSeries:
    def __init__(self, name: str, publisher: str = ""):
        self.name = name
        self.publisher = publisher
        self.issues: List[ComicIssue] = []

    def add_issue(self, issue: ComicIssue):
        self.issues.append(issue)


def build_predicate(issue: ComicIssue, conditions: Dict[str, Any]) -> bool:
    for key, value in conditions.items():
        if key == "title" and issue.title.lower() != str(value).lower():
            return False
        if key == "issue_number" and issue.issue_number != value:
            return False
        if key == "publisher" and issue.publisher.lower() != str(value).lower():
            return False
        if key == "series" and not any(s.name.lower() == str(value).lower() for s in issue._series_list):
            return False
    return True


def preview_changes(issues: List[ComicIssue], conditions: Dict[str, Any], updates: Dict[str, Any]) -> List[Dict[str, Any]]:
    previews: List[Dict[str, Any]] = []
    for issue in issues:
        if build_predicate(issue, conditions):
            preview: Dict[str, Any] = {
                "title": issue.title,
                "issue_number": issue.issue_number,
                "publisher": issue.publisher,
                "status": issue.status,
                "changes": {}
            }
            for key, value in updates.items():
                preview["changes"][key] = value
            previews.append(preview)
    return previews


def apply_bulk_update(issues: List[ComicIssue], conditions: Dict[str, Any], updates: Dict[str, Any]) -> int:
    affected_count = 0
    for issue in issues:
        if build_predicate(issue, conditions):
            for key, value in updates.items():
                if hasattr(issue, key):
                    setattr(issue, key, value)
            affected_count += 1
    return affected_count
