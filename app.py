import os
import time
from fastapi import FastAPI
from diskcache import Cache

app = FastAPI()

# 所有 worker 都指向同一個磁碟資料夾 => 共享狀態
CACHE_DIR = "./demo_diskcache_cancel"
cache = Cache(CACHE_DIR)

@app.get("/whoami")
def whoami():
    # 用來觀察目前是哪個 worker process 在回應
    return {"pid": os.getpid(), "cache_dir": CACHE_DIR}

@app.post("/cancel/{job_id}")
def cancel(job_id: str):
    cache.set(f"cancel:{job_id}", True, expire=300)  # 5 分鐘自動過期
    return {"ok": True, "job_id": job_id, "pid": os.getpid(), "cancel_set": True}

@app.get("/check/{job_id}")
def check(job_id: str):
    return {
        "job_id": job_id,
        "pid": os.getpid(),
        "cancelled": bool(cache.get(f"cancel:{job_id}", default=False)),
    }

@app.post("/start/{job_id}")
def start(job_id: str):
    """
    模擬長任務：跑 10 秒，每 0.2 秒檢查一次 cancel flag
    注意：這裡用 time.sleep 是同步阻塞，只是為了示範 cancel flag 跨 worker 可見
    """
    for i in range(50):  # 50 * 0.2s = 10s
        if cache.get(f"cancel:{job_id}", default=False):
            return {
                "job_id": job_id,
                "pid": os.getpid(),
                "status": "cancelled",
                "at_step": i,
            }
        time.sleep(0.2)

    return {"job_id": job_id, "pid": os.getpid(), "status": "done"}
