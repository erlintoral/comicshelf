# === Stage 15: Слияние записей ===
# Project: ComicShelf
merge_issues = lambda a, b: {
    "title": a["title"] if a["title"] != b["title"] else b["title"],
    "number": a["number"] if a["number"] != b["number"] else b["number"],
    "publisher": a["publisher"] if a["publisher"] != b["publisher"] else b["publisher"],
    "status": a["status"] if a["status"] != b["status"] else b["status"],
}

merge_issues({
    "title": "Doom Patrol",
    "number": 1,
    "publisher": "DC Comics",
    "status": "ongoing",
}, {
    "title": "Doom Patrol",
    "number": 1,
    "publisher": "DC Comics",
    "status": "cancelled",
})
