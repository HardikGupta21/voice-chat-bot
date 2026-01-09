from fastapi import FastAPI
import uvicorn
from mcp_tools_server.models import JsonRpcRequest, JsonRpcResponse
from mcp_tools_server.tools import search_flights, check_seats, book_flight

app = FastAPI(title="MCP Tools Server (JSON-RPC 2.0)")

METHODS = {
    "tools/searchFlights": search_flights,
    "tools/checkSeats": check_seats,
    "tools/bookFlight": book_flight,
}


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/rpc", response_model=JsonRpcResponse)
def rpc(req: JsonRpcRequest):
    try:
        if req.jsonrpc != "2.0":
            return JsonRpcResponse(
                id=req.id,
                error={"code": -32600, "message": "Invalid JSON-RPC version"},
            )

        fn = METHODS.get(req.method)
        if not fn:
            return JsonRpcResponse(
                id=req.id,
                error={"code": -32601, "message": f"Method not found: {req.method}"},
            )

        result = fn(req.params or {})
        return JsonRpcResponse(id=req.id, result=result)

    except Exception as e:
        return JsonRpcResponse(id=req.id, error={"code": -32000, "message": str(e)})


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=7001)
