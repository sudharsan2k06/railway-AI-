"""
search_logic.py
Search functions over the mock train database. Kept separate from
trains_database.py so the "data layer" and "query layer" are cleanly split —
this makes it trivial to swap trains_database.py for a real API later
without touching any search logic.
"""

from trains_database import get_all_trains


def search_by_train_number(train_number: str):
    trains = get_all_trains()
    for train in trains:
        if train["train_number"] == train_number.strip():
            return train
    return None


def search_by_train_name(name_query: str):
    name_query = name_query.lower().strip()
    trains = get_all_trains()
    return [t for t in trains if name_query in t["train_name"].lower()]


def search_by_route(source: str, destination: str):
    source = source.lower().strip()
    destination = destination.lower().strip()
    trains = get_all_trains()
    return [
        t for t in trains
        if source in t["source"].lower() and destination in t["destination"].lower()
    ]


def search_by_source(source: str):
    source = source.lower().strip()
    trains = get_all_trains()
    return [t for t in trains if source in t["source"].lower()]


def search_by_destination(destination: str):
    destination = destination.lower().strip()
    trains = get_all_trains()
    return [t for t in trains if destination in t["destination"].lower()]


def build_context_for_query(user_query: str) -> str:
    """
    Very lightweight keyword matching: pulls out any trains whose name,
    source, or destination appears in the user's free-text query, and
    formats them into a context string to hand to Claude.

    This is intentionally simple (no NLP/embedding search) — good enough
    for a demo, and a great talking point in an interview about how you'd
    upgrade it (e.g. embeddings, entity extraction) given more time.
    """
    trains = get_all_trains()
    query_lower = user_query.lower()
    matches = []

    for t in trains:
        haystack = f"{t['train_name']} {t['source']} {t['destination']} {t['train_number']}".lower()
        if any(word in haystack for word in query_lower.split() if len(word) > 3):
            matches.append(t)

    if not matches:
        # No direct match — hand over the full database so Claude can still
        # be helpful (e.g. suggest closest options).
        matches = trains

    lines = []
    for t in matches:
        lines.append(
            f"Train {t['train_number']} ({t['train_name']}): "
            f"{t['source']} to {t['destination']}, "
            f"departs {t['departure_time']}, arrives {t['arrival_time']}, "
            f"platform {t['platform']}, runs {t['days_of_operation']}, "
            f"classes: {', '.join(t['classes'])}."
        )
    return "\n".join(lines)
