import redis.asyncio as redis
from app.config import settings
class StreamManager:
    def __init__(self, group="gemini-workers", consumer="worker-1"):
        self.client = redis.from_url(settings.redis_url, decode_responses=True)
        self.group, self.consumer = group, consumer
        self.streams = {"signals":"stream:signals","orders":"stream:orders","fills":"stream:executions"}
    async def setup(self):
        for s in self.streams.values():
            try: await self.client.xgroup_create(s, self.group, id="0", mkstream=True)
            except redis.ResponseError as e:
                if "BUSYGROUP" not in str(e): raise
    async def publish(self, stream, data): return await self.client.xadd(f"stream:{stream}", data, maxlen=100000, approximate=True)
    async def consume(self, stream, count=10, timeout=2000):
        resp = await self.client.xreadgroup(self.group, self.consumer, {f"stream:{stream}": ">"}, count=count, block=timeout)
        out = []
        if resp:
            for _, msgs in resp:
                for mid, fields in msgs:
                    out.append((mid, fields))
                    await self.client.xack(f"stream:{stream}", self.group, mid)
        return out
