import httpx, time, logging
from app.config import settings
logger = logging.getLogger("GEMINI.Alerts")
class AlertWebhook:
    async def send_telegram(self, msg): pass
    async def kill_switch_alert(self, reason, pnl_pct, trades):
        logger.warning(f"🛑 KILL SWITCH: {reason} | PnL: {pnl_pct}% | Trades: {trades}")
alert_sender = AlertWebhook()
