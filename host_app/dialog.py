from typing import Any, Dict
from host_app.mcp_client import McpClient
from host_app.acp_client import AcpAgentClient


class DialogManager:

    def __init__(self, mcp: McpClient, acp: AcpAgentClient):
        self.mcp = mcp
        self.acp = acp
        self.state: Dict[str, Any] = {"session_id": "s1", "last_search": []}

    def handle(self, intent: str, entities: Dict[str, Any], raw_text: str) -> Dict[str, Any]:

        if intent == "search_flights":
            missing = [k for k in ("from", "to", "date") if k not in entities]
            if missing:
                return {"reply": f"Missing info: {', '.join(missing)}. Example: search flights from DEL to BOM on 2026-01-15"}

            flights = self.mcp.call(
                "tools/searchFlights",
                {"from": entities["from"], "to": entities["to"], "date": entities["date"]},
            )
            self.state["last_search"] = flights or []

            if not flights:
                return {"reply": "No flights found for that route/date."}

            cheapest = min(flights, key=lambda x: x.get("price", 10**9))
            return {
                "reply": f"I found {len(flights)} flights. Cheapest is {cheapest['flight_id']} for ₹{cheapest['price']}. "
                         f"Say: 'check seats for {cheapest['flight_id']}' or 'book flight {cheapest['flight_id']}'."
            }

        if intent == "check_seats":
            flight_id = entities.get("flight_id")
            if not flight_id:
                return {"reply": "Please provide flight id. Example: check seats for 6E-202"}

            info = self.mcp.call("tools/checkSeats", {"flight_id": flight_id})
            available = info.get("available", 0)
            classes = info.get("classes", [])
            return {"reply": f"{flight_id} has {available} seats left. Classes: {', '.join(classes) if classes else 'N/A'}."}

        if intent == "book_flight":
            flight_id = entities.get("flight_id")
            passenger = entities.get("passenger")
            if not flight_id:
                return {"reply": "Please provide flight id. Example: book flight 6E-202"}

            result = self.mcp.call(
                "tools/bookFlight",
                {"flight_id": flight_id, "passenger": passenger or {"name": "Hardik"}},
            )

            if result.get("status") != "CONFIRMED":
                return {"reply": f"Booking failed: {result.get('reason', 'unknown reason')}"}

            return {"reply": f"Booked! Booking id: {result['booking_id']} for flight {result['flight_id']}."}

        if intent == "seat_recommendation":
            context = {"last_search": self.state.get("last_search", [])}
            msg = self.acp.run(raw_text, context=context, session_id=self.state["session_id"])
            return {"reply": msg}

        return {"reply": "I can help with: 'search flights ...', 'check seats ...', 'book flight ...', or ask for seat recommendation."}
