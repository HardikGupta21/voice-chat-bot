from pydantic import BaseModel
from typing import Any, Dict, Optional


class AgentRunRequest(BaseModel):
    session_id: Optional[str] = None
    input: Dict[str, Any]


class AgentRunResponse(BaseModel):
    session_id: Optional[str] = None
    output: Dict[str, Any]
