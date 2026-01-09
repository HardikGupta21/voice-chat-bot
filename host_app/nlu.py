import re
from typing import Any, Dict, Tuple


def extract_intent_entities(text: str) -> Tuple[str, Dict[str, Any]]:

    t = (text or "").strip().lower()
    entities: Dict[str, Any] = {}

    if ("search" in t or "find" in t) and "flight" in t:
        m = re.search(
            r"from\s+([a-z]{3})\s+to\s+([a-z]{3}).*?(\d{4}-\d{2}-\d{2})",
            t,
            re.IGNORECASE,
        )
        if m:
            entities["from"] = m.group(1).upper()
            entities["to"] = m.group(2).upper()
            entities["date"] = m.group(3)
        return "search_flights", entities

    if ("check" in t or "seats" in t) and "seat" in t:
        m = re.search(r"\b([a-z0-9]{1,3}-\d{2,4})\b", t, re.IGNORECASE)
        if m:
            entities["flight_id"] = m.group(1).upper()
        return "check_seats", entities

    if "book" in t and "flight" in t:
        m = re.search(r"\b([a-z0-9]{1,3}-\d{2,4})\b", t, re.IGNORECASE)
        if m:
            entities["flight_id"] = m.group(1).upper()
        entities["passenger"] = {"name": "Hardik"}
        return "book_flight", entities

    if "recommend" in t and "seat" in t:
        return "seat_recommendation", entities
    if "legroom" in t or "window seat" in t or "aisle" in t:
        return "seat_recommendation", entities

    return "unknown", entities
