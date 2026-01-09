from pydantic import BaseModel
from typing import Any, Dict, Optional


class ChatRequest(BaseModel):
    text: Optional[str] = None


class ChatResponse(BaseModel):
    reply: str
    intent: str
    entities: Dict[str, Any]
    debug: Dict[str, Any] = {}
