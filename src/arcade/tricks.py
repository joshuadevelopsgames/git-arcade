import json
from pathlib import Path

DATA = Path(__file__).parent / "data" / "tricks.json"


def load_tricks():
    return json.loads(DATA.read_text(encoding="utf-8"))


def search(tricks, query):
    q = query.lower()
    return [
        t for t in tricks
        if q in t["title"].lower() or q in t["body"].lower() or q in t["slug"].lower()
    ]


def show(tricks, slug):
    return next((t for t in tricks if t["slug"] == slug), None)
