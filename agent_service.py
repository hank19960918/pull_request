from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class AgentReq(BaseModel):
    text: str

@app.get("/healthz")
def healthz():
    return {"ok": True, "service": "agent"}

@app.post("/run")
def run(req: AgentReq):
    # 這裡你可以換成 LangGraph / LLM 等
    return {"agent_result": f"Agent received: {req.text}"}
