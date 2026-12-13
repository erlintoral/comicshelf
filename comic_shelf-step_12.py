# === Stage 12: Группировка ===
# Project: ComicShelf
from collections import Counter


def group_by_issue_number(issues):
    grouped = {}
    for issue in issues:
        number = issue.number
        grouped.setdefault(number, []).append(issue)
    return grouped


def count_by_issue_number(issues):
    counts = Counter(issue.number for issue in issues)
    return dict(counts)


def summarize(issues):
    grouped = group_by_issue_number(issues)
    summary = {}
    for number, group in grouped.items():
        summary[number] = {
            "count": len(group),
            "issues": group,
        }
    return summary


def top_issue_numbers(issues, limit=5):
    counts = Counter(issue.number for issue in issues)
    return counts.most_common(limit)


class IssueGroup:
    def __init__(self, number, issues):
        self.number = number
        self.issues = issues

    @property
    def count(self):
        return len(self.issues)

    def __repr__(self):
        return f"IssueGroup(number={self.number}, count={self.count})"

    def __eq__(self, other):
        if not isinstance(other, IssueGroup):
            return NotImplemented
        return self.number == other.number and sorted(
            self.issues) == sorted(other.issues)

    def __hash__(self):
        return hash((self.number, tuple(sorted(self.issues))))
