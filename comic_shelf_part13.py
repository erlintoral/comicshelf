# === Stage 13: Постраничный вывод ===
# Project: ComicShelf
from typing import Generic, TypeVar

T = TypeVar("T")


class Paginator(Generic[T]):
    def __init__(self, items, page_size=10, page=1):
        self.items = list(items)
        self.page_size = max(1, page_size)
        self.page = max(1, page)

    @property
    def total_pages(self):
        return (len(self.items) + self.page_size - 1) // self.page_size

    def __iter__(self):
        start = (self.page - 1) * self.page_size
        end = start + self.page_size
        return iter(self.items[start:end])


class ComicIssuePaginator(Paginator):
    def __init__(self, issues, page_size=10, page=1):
        super().__init__(issues, page_size=page_size, page=page)
        self.issues = self.items

    def get_page(self):
        return list(self.__iter__())
