from pydantic import BaseModel, Field
from typing import Dict, Any
class TradeSignal(BaseModel):
    symbol: str
    direction: str
    confidence: float = Field(ge=0, le=1)
    risk_reward: float
    factors: Dict[str, Any]
def evaluate_confluence(scores: Dict[str, float], weights={"technical":0.3,"smc":0.25,"pattern":0.2,"sentiment":0.15,"regime":0.1}) -> float:
    return max(0.0, min(1.0, sum(weights.get(k,0)*scores.get(k,0) for k in weights)))
def generate_signal(data: Dict[str, Any], threshold: float = 0.72) -> TradeSignal | None:
    if data.get("risk_reward", 1.0) < 2.0: return None
    conf = evaluate_confluence(data)
    return TradeSignal(symbol=data["symbol"], direction="BUY" if data.get("technical_score",0)>0.5 else "SELL", confidence=round(conf,3), risk_reward=round(data.get("risk_reward",0),2), factors=data) if conf >= threshold else None
