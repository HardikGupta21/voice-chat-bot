from pydantic import BaseModel


class Settings(BaseModel):
    host_port: int = 7000
    mcp_rpc_url: str = "http://127.0.0.1:7001/rpc"
    acp_agent_url: str = "http://127.0.0.1:7002"


settings = Settings()
