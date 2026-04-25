from prometheus_client import Counter, Histogram, Gauge, start_http_server
import time
ORDERS_SENT = Counter("gemini_orders_sent_total", "Total orders sent", ["broker", "symbol", "side"])
ORDERS_REJECTED = Counter("gemini_orders_rejected_total", "Rejected orders", ["broker", "reason"])
ORDER_LATENCY = Histogram("gemini_order_latency_ms", "Order execution latency", buckets=[10,50,100,250,500,1000])
KILL_SWITCH = Gauge("gemini_kill_switch_active", "Kill switch status")
DAILY_PNL_PCT = Gauge("gemini_daily_pnl_pct", "Daily PnL %")
ACTIVE_POSITIONS = Gauge("gemini_active_positions", "Open positions")
def init_metrics(port: int = 9090):
    start_http_server(port)
def track_latency(func):
    def wrapper(*a, **kw):
        t = time.time()
        try: return func(*a, **kw)
        finally: ORDER_LATENCY.observe((time.time()-t)*1000)
    return wrapper
