from typing import Any, Dict, List

FAKE_FLIGHTS = [
    {"flight_id": "AI-101", "from": "DEL", "to": "BOM", "date": "2026-01-15", "price": 5200},
    {"flight_id": "6E-202", "from": "DEL", "to": "BOM", "date": "2026-01-15", "price": 4800},
    {"flight_id": "SG-330", "from": "DEL", "to": "BOM", "date": "2026-01-15", "price": 5050},
]

SEATS = {
    "AI-101": {"available": 3, "classes": ["ECONOMY", "BUSINESS"]},
    "6E-202": {"available": 12, "classes": ["ECONOMY"]},
    "SG-330": {"available": 0, "classes": ["ECONOMY"]},
}

BOOKINGS: List[Dict[str, Any]] = []


def search_flights(params: Dict[str, Any]):
    src = params.get("from")
    dst = params.get("to")
    date = params.get("date")

    if not src or not dst or not date:
        raise ValueError("Required params: from, to, date")

    return [
        f for f in FAKE_FLIGHTS
        if f["from"] == src and f["to"] == dst and f["date"] == date
    ]


def check_seats(params: Dict[str, Any]):
    flight_id = params.get("flight_id")
    if not flight_id:
        raise ValueError("Required param: flight_id")

    return SEATS.get(flight_id, {"available": 0, "classes": []})


def book_flight(params: Dict[str, Any]):
    flight_id = params.get("flight_id")
    passenger = params.get("passenger")

    if not flight_id or not passenger:
        raise ValueError("Required params: flight_id, passenger")

    seat_info = SEATS.get(flight_id)
    if not seat_info or seat_info["available"] <= 0:
        return {"status": "FAILED", "reason": "No seats available"}

    seat_info["available"] -= 1

    booking = {
        "status": "CONFIRMED",
        "booking_id": f"BK-{len(BOOKINGS) + 1:04d}",
        "flight_id": flight_id,
        "passenger": passenger,
    }
    BOOKINGS.append(booking)
    return booking
