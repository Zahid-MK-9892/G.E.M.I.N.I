from app.config import settings
class RiskEngine:
    def __init__(self, balance: float):
        self.balance, self.max_risk = balance, settings.max_risk_per_trade
        self.daily_pnl = 0.0
    def validate(self, projected_loss: float) -> bool:
        if settings.kill_switch and abs(self.daily_pnl) > (self.balance * settings.max_daily_loss):
            raise RuntimeError("🛑 KILL_SWITCH TRIGGERED")
        return True
    def record_pnl(self, pnl: float): self.daily_pnl += pnl
