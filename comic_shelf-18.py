# === Stage 18: Смена статуса ===
# Project: ComicShelf
from enum import Enum


class IssueStatus(Enum):
    RELEASED = "released"
    UPCOMING = "upcoming"
    HELD = "held"
    SKIPPED = "skipped"


class Issue:
    def __init__(self, title, number, publisher):
        self.title = title
        self.number = number
        self.publisher = publisher
        self.status = IssueStatus.UPCOMING
        self.history = []

    def change_status(self, new_status, reason=None):
        allowed = {
            IssueStatus.UPCOMING: {IssueStatus.RELEASED, IssueStatus.HELD, IssueStatus.SKIPPED},
            IssueStatus.RELEASED: {IssueStatus.RELEASED, IssueStatus.HOLD},
            IssueStatus.HELD: {IssueStatus.RELEASED, IssueStatus.SKIPPED},
            IssueStatus.SKIPPED: {IssueStatus.SKIPPED},
        }

        if new_status == self.status and not reason:
            raise ValueError("Статус уже такой и причина не указана")

        if new_status not in allowed.get(self.status, set()):
            raise ValueError(
                f"Запрещённый переход из {self.status.value} в {new_status.value}"
            )

        self.status = new_status
        self.history.append((new_status.value, reason))
        return self.status.value
