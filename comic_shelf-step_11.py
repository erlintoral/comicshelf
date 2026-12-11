# === Stage 11: Теги ===
# Project: ComicShelf
from collections import defaultdict


class IssueTag:
    def __init__(self, name):
        self.name = name


class IssueTags:
    def __init__(self):
        self._tags = set()

    def add(self, name):
        self._tags.add(name)

    def remove(self, name):
        self._tags.discard(name)

    def has(self, name):
        return name in self._tags

    def names(self):
        return sorted(self._tags)


class IssueTagIndex:
    def __init__(self):
        self._by_name = defaultdict(set)

    def register(self, issue, name):
        self._by_name[name].add(issue)

    def search(self, name):
        return sorted(self._by_name.get(name, ()), key=lambda i: i.name)
