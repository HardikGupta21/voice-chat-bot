from fastapi import FastAPI
from host_app.config import settings
from host_app.models import ChatRequest, ChatResponse
from host_app.asr import ASRService
from host_app.nlu import extract_intent_entities
from host_app.mcp_client import McpClient
from host_app.acp_client import AcpAgentClient
from host_app.dialog import DialogManager
import uvicorn

app = FastAPI(title="Host Voice Chatbot (ASR + NLU + Dialog + MCP + ACP)")

asr = ASRService()
mcp = McpClient(settings.mcp_rpc_url)
acp = AcpAgentClient(settings.acp_agent_url)
dm = DialogManager(mcp=mcp, acp=acp)


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    text = asr.transcribe(req.text)

    intent, entities = extract_intent_entities(text)

    out = dm.handle(intent=intent, entities=entities, raw_text=text)

    return ChatResponse(
        reply=out["reply"],
        intent=intent,
        entities=entities,
        debug={"raw_text": text},
    )


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=settings.host_port)
