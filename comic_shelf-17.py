# === Stage 17: Статусы записей ===
# Project: ComicShelf
"""Модуль ComicShelf: статусы жизненного цикла выпуска и допустимые переходы.

Определяет статусы (состояния) выпуска комикса и таблицу допустимых переходов
между ними. Это отдельный самодостаточный модуль на стандартной библиотеке.
"""

from __future__ import annotations

from enum import Enum


class IssueStatus(Enum):
    """Статусы жизненного цикла выпуска комикса.

    Порядок перечисления отражает типичную последовательность: выпуск
    сначала создаётся в черновике, затем выпускается, возможно уходит
    в архив, а при завершении серии помечается как отменённый или
    исключённый.
    """

    DRAFT = "Черновик"
    RELEASED = "Выпущен"
    ARCHIVED = "В архиве"
    CANCELLED = "Отменён"
    SKIPPED = "Пропущен"
    EXCLUDED = "Исключён"


# Допустимые переходы между статусами выпуска.
# Ключ — исходный статус, значение — множество допустимых целевых статусов.
ALLOWED_TRANSITIONS: dict[IssueStatus, frozenset[IssueStatus]] = {
    IssueStatus.DRAFT: {
        IssueStatus.DRAFT,
        IssueStatus.RELEASED,
        IssueStatus.SKIPPED,
    },
    IssueStatus.RELEASED: {
        IssueStatus.RELEASED,
        IssueStatus.ARCHIVED,
        IssueStatus.CANCELLED,
        IssueStatus.EXCLUDED,
    },
    IssueStatus.ARCHIVED: {
        IssueStatus.ARCHIVED,
        IssueStatus.CANCELLED,
    },
    IssueStatus.CANCELLED: {
        IssueStatus.CANCELLED,
    },
    IssueStatus.SKIPPED: {
        IssueStatus.SKIPPED,
    },
    IssueStatus.EXCLUDED: {
        IssueStatus.EXCLUDED,
    },
}


def can_transition(
    current: IssueStatus,
    target: IssueStatus,
) -> bool:
    """Возвращает True, если переход из current в target допустим.

    Переход к текущему же статусу (без изменений) всегда допустим.
    """
    if current is target:
        return True
    return target in ALLOWED_TRANSITIONS.get(current, frozenset())
