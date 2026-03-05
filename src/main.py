import asyncio
from fastapi import FastAPI, HTTPException
from src.bootstrap.system_scanner import scan_system
from src.agents.watcher_agent import WatcherAgent
from src.agents.market_scan_agent import MarketScanAgent
from src.agents.competitor_map_agent import CompetitorMapAgent
from src.agents.feature_gap_agent import FeatureGapAgent
from src.agents.signal_detect_agent import SignalDetectAgent
from src.agents.forecast_agent import ForecastAgent
from src.agents.alert_agent import AlertAgent
from src.agents.learn_agent import LearnAgent
from src.payments.stripe_gate import StripeGate

app = FastAPI(title="Git.Intelli", version="1.0.0")

@app.on_event("startup")
async def startup_event():
    await scan_system()

@app.get("/api/system/profile")
async def get_system_profile():
    from src.bootstrap.system_profile import load_system_profile
    return load_system_profile()

@app.post("/api/market/configure")
async def configure_market(category: str, seed_competitors: list):
    from src.bootstrap.market_config import save_market_config
    save_market_config(category, seed_competitors)
    return {"status": "configured"}

@app.get("/api/market/landscape")
async def get_competitor_landscape():
    agent = CompetitorMapAgent()
    return await agent.run()

@app.get("/api/market/gaps")
async def get_feature_gaps():
    agent = FeatureGapAgent()
    return await agent.run()

@app.get("/api/signals/feed")
async def get_signal_feed():
    agent = SignalDetectAgent()
    return await agent.run()

@app.get("/api/forecast/current")
async def get_current_forecast():
    agent = ForecastAgent()
    return await agent.run()

@app.get("/api/forecast/accuracy")
async def get_forecast_accuracy():
    agent = LearnAgent()
    return await agent.validate_forecasts()

@app.get("/api/memory/signals")
async def get_signal_patterns():
    from src.memory.market_signal_store import MarketSignalStore
    store = MarketSignalStore()
    return store.query_signal_patterns()

@app.get("/api/memory/forecasts")
async def get_forecast_history():
    from src.memory.meta_learner import MetaLearner
    learner = MetaLearner()
    return learner.load_forecast_history()

@app.post("/api/payments/subscribe")
async def subscribe_payment(tier: str):
    gate = StripeGate()
    return await gate.process_subscription(tier)

@app.get("/health")
async def health_check():
    return {
        "competitors_tracked": 10,
        "signals_processed_today": 256,
        "forecast_accuracy_90d": 0.78,
        "memory_hit_rate": 0.92
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)