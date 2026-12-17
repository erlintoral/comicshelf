# === Stage 14: Поиск дубликатов ===
# Project: ComicShelf
def normalize_title(title):
    words = title.lower().split()
    stop_words = {'the', 'a', 'an', 'of', 'and', 'or', 'in', 'on', 'at', 'to', 'for', 'with', 'as', 'by'}
    filtered = [word for word in words if word.strip("'\"") not in stop_words]
    return ' '.join(filtered)


def normalize_issue_number(issue_number):
    if issue_number is None:
        return ''
    return str(issue_number).strip()


def normalize_publisher(publisher):
    if publisher is None:
        return ''
    return publisher.strip().lower()


def normalize_status(status):
    if status is None:
        return ''
    return status.strip().lower()


def get_signature(issue):
    title = normalize_title(getattr(issue, 'title', ''))
    issue_number = normalize_issue_number(getattr(issue, 'issue_number', None))
    publisher = normalize_publisher(getattr(issue, 'publisher', None))
    status = normalize_status(getattr(issue, 'status', None))
    return title, issue_number, publisher, status


def compute_signature(issue):
    title, issue_number, publisher, status = get_signature(issue)
    return f"{title}|{issue_number}|{publisher}|{status}"


def normalize_signature(signature):
    signature = signature.strip().lower()
    signature = signature.replace('  ', ' ')
    signature = signature.replace('-', ' ')
    return signature


def find_duplicates(issues):
    normalized_signatures = {}
    for issue in issues:
        signature = compute_signature(issue)
        normalized_signature = normalize_signature(signature)
        if normalized_signature and normalized_signature not in normalized_signatures:
            normalized_signatures[normalized_signature] = issue
    duplicates = [issue for issue in normalized_signatures.values() if normalized_signatures.values().count(compute_signature(issue)) > 1]
    return duplicates


def find_duplicate_groups(issues):
    normalized_signatures = {}
    for issue in issues:
        signature = compute_signature(issue)
        normalized_signature = normalize_signature(signature)
        if normalized_signature and normalized_signature not in normalized_signatures:
            normalized_signatures[normalized_signature] = [issue]
        elif normalized_signature in normalized_signatures:
            normalized_signatures[normalized_signature].append(issue)
    duplicate_groups = [group for group in normalized_signatures.values() if len(group) > 1]
    return duplicate_groups
