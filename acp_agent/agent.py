from fastapi import FastAPI
import uvicorn
from acp_agent.models import AgentRunRequest, AgentRunResponse
from acp_agent.logic import seat_specialist

app = FastAPI(title="ACP/A2A Specialist Agent (Simplified REST)")


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/agent/run", response_model=AgentRunResponse)
def run(req: AgentRunRequest):
    session_id = req.session_id or "s1"
    text = (req.input or {}).get("text", "")
    context = (req.input or {}).get("context", {}) or {}

    output = seat_specialist(text=text, context=context)
    return AgentRunResponse(session_id=session_id, output=output)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=7002)
