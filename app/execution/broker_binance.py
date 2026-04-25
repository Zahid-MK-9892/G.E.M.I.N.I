import ccxt, asyncio
from app.config import settings
from app.execution.broker_base import BrokerAdapter, OrderRequest
class BinanceBroker(BrokerAdapter):
    def __init__(self):
        self.exchange = ccxt.binance({"apiKey": settings.binance_api_key, "secret": settings.binance_secret})
        if settings.binance_paper: self.exchange.set_sandbox_mode(True)
    async def connect(self): self.exchange.load_markets()
    async def place_order(self, order: OrderRequest):
        return await asyncio.to_thread(self.exchange.create_order, order.symbol, "market", order.side, order.qty)
    async def cancel_order(self, order_id): return await asyncio.to_thread(self.exchange.cancel_order, order_id)
    async def get_positions(self): return []
