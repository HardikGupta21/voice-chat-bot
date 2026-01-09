from typing import Any, Dict, Optional
import requests


class AcpAgentClient:

    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")

    def run(self, text: str, context: Optional[Dict[str, Any]] = None, session_id: str = "s1") -> str:
        payload = {
            "session_id": session_id,
            "input": {"text": text, "context": context or {}},
        }
        resp = requests.post(f"{self.base_url}/agent/run", json=payload, timeout=15)
        resp.raise_for_status()
        data = resp.json()
        return data["output"]["text"]
