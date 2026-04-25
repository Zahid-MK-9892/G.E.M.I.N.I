import hashlib, json, time, logging
from app.core.db import async_session
from sqlalchemy import text
logger = logging.getLogger("GEMINI.Audit")
class AuditChain:
    def __init__(self): self._last_hash = "GENESIS"
    async def log_event(self, event_type, payload):
        data = json.dumps(payload, sort_keys=True)
        new_hash = hashlib.sha256(f"{self._last_hash}{data}".encode()).hexdigest()
        async with async_session() as s:
            await s.execute(text("INSERT INTO audit_logs (event_type, payload, prev_hash, hash, created_at) VALUES (:e, :p, :ph, :h, NOW())"), {"e":event_type, "p":json.dumps(payload), "ph":self._last_hash, "h":new_hash})
            await s.commit()
        self._last_hash = new_hash
audit_logger = AuditChain()
