from fastapi import FastAPI, Response
from app.config import settings
from app.core.db import get_db, engine, Base
from app.core.metrics import init_metrics, KILL_SWITCH
from prometheus_fastapi_instrumentator import Instrumentator
from contextlib import asynccontextmanager
import logging

logging.basicConfig(level=getattr(logging, settings.log_level))
logger = logging.getLogger("G.E.M.I.N.I")

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("🚀 G.E.M.I.N.I Core Initializing...")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    init_metrics()
    Instrumentator().instrument(app).expose(app, endpoint="/metrics")
    KILL_SWITCH.set(1 if settings.kill_switch else 0)
    logger.info("✅ DB Schema synced. All systems online.")
    yield
    logger.info("🛑 G.E.M.I.N.I Shutting down gracefully.")

app = FastAPI(title="G.E.M.I.N.I Trading Engine", lifespan=lifespan)

@app.get("/health")
def health():
    return {"status": "operational", "mode": settings.environment, "risk_active": settings.kill_switch}

@app.post("/api/signals/process")
def process_signal(data: dict):
    from app.strategy.confluence import generate_signal
    sig = generate_signal(data)
    if not sig:
        return {"status": "filtered", "reason": "confluence_threshold_not_met_or_rr<2"}
    return {"status": "approved", "signal": sig.model_dump()}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
