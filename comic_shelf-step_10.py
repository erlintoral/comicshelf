# === Stage 10: Поиск по нескольким словам ===
# Project: ComicShelf
from typing import Iterable, List, Optional, Set


class ComicIssue:
    def __init__(self, title: str, number: str, publisher: str, status: str) -> None:
        self.title = title
        self.number = number
        self.publisher = publisher
        self.status = status

    def matches(self, query: str) -> bool:
        query = query.strip().lower()
        if not query:
            return True
        return any(word in self.title or word in self.number or word in self.publisher or word in self.status for word in query.split())


def parse_query(query: str) -> List[str]:
    query = query.strip().lower()
    required: Set[str] = set()
    excluded: Set[str] = set()
    for token in query.split():
        if token.startswith("-"):
            excluded.add(token[1:].strip())
        else:
            required.add(token)
    return list(required)


def find_issues(issues: Iterable[ComicIssue], query: str) -> List[ComicIssue]:
    required = parse_query(query)
    result: List[ComicIssue] = []
    for issue in issues:
        if required and not any(word in issue.title or word in issue.number or word in issue.publisher or word in issue.status for word in required):
            continue
        if excluded and any(word in issue.title or word in issue.number or issue.publisher or word in issue.status for word in excluded):
            continue
        result.append(issue)
    return result


def find_issues_with_keywords(issues: Iterable[ComicIssue], query: str) -> List[ComicIssue]:
    required = parse_query(query)
    result: List[ComicIssue] = []
    for issue in issues:
        if required and not any(word in issue.title or word in issue.number or word in issue.publisher or word in issue.status for word in required):
            continue
        if excluded and any(word in issue.title or word in issue.number or issue.publisher or word in issue.status for word in excluded):
            continue
        result.append(issue)
    return result
