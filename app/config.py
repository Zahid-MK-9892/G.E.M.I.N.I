from pydantic_settings import BaseSettings
from typing import Literal

class Settings(BaseSettings):
    upstox_api_key: str = ""
    upstox_access_token: str = ""
    shoonya_uid: str = ""
    shoonya_pwd: str = ""
    shoonya_totp: str = ""
    binance_api_key: str = ""
    binance_secret: str = ""
    binance_paper: bool = True
    news_api_key: str = ""
    tradingview_webhook_secret: str = ""
    telegram_bot_token: str = ""
    telegram_alert_chat_id: str = ""
    slack_webhook_url: str = ""
    database_url: str = "postgresql+asyncpg://gemini:securepass@localhost:5432/gemini_db"
    redis_url: str = "redis://localhost:6379/0"
    max_risk_per_trade: float = 0.02
    max_daily_loss: float = 0.05
    kill_switch: bool = True
    environment: Literal["paper", "live"] = "paper"
    log_level: str = "INFO"
    max_allowed_slippage_bps: float = 8.0
    arb_spread_bps: float = 12.0

    model_config = {"env_file": ".env", "case_sensitive": False}

settings = Settings()
