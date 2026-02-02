from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx

app = FastAPI()

AGENT_URL = "https://127.0.0.1:8001/run"  # agent 的 https endpoint

class BackendReq(BaseModel):
    text: str

@app.get("/healthz")
def healthz():
    return {"ok": True, "service": "backend"}

@app.post("/chat")
async def chat(req: BackendReq):
    # self-signed 憑證：開發時先關閉驗證（正式環境不要這樣做）
    async with httpx.AsyncClient(verify=False, timeout=30.0) as client:
        try:
            r = await client.post(AGENT_URL, json={"text": req.text})
            r.raise_for_status()
        except httpx.RequestError as e:
            raise HTTPException(status_code=502, detail=f"Agent unreachable: {e}") from e
        except httpx.HTTPStatusError as e:
            raise HTTPException(status_code=502, detail=f"Agent error: {e.response.text}") from e

    return {
        "backend_echo": req.text,
        "agent_response": r.json(),
    }
