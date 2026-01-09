from typing import Any, Dict


def seat_specialist(text: str, context: Dict[str, Any]) -> Dict[str, Any]:
    t = (text or "").lower()
    last_search = context.get("last_search", [])

    if "window" in t:
        msg = "Recommendation: choose a window seat (e.g., 12A/14A) if available."
    elif "aisle" in t:
        msg = "Recommendation: choose an aisle seat for easier movement (e.g., 12C/14C) if available."
    elif "legroom" in t or "extra leg" in t:
        msg = "Recommendation: try exit-row seats for extra legroom, otherwise pick an aisle seat in front rows."
    else:
        msg = "Tell me your preference: window / aisle / legroom, and I’ll suggest the best option."

    if last_search:
        cheapest = min(last_search, key=lambda x: x.get("price", 10**9))
        msg += f" (From your last search, cheapest was {cheapest.get('flight_id')}.)"

    return {"text": msg}
