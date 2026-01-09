from typing import Any, Dict
import requests


class McpClient:

    def __init__(self, rpc_url: str):
        self.rpc_url = rpc_url
        self._id = 0

    def call(self, method: str, params: Dict[str, Any]) -> Any:
        self._id += 1
        payload = {
            "jsonrpc": "2.0",
            "id": self._id,
            "method": method,
            "params": params,
        }
        resp = requests.post(self.rpc_url, json=payload, timeout=15)
        resp.raise_for_status()
        data = resp.json()
        if "error" in data and data["error"] is not None:
            raise RuntimeError(data["error"].get("message", "Unknown MCP error"))
        return data.get("result")
