import json
import os

def save_market_config(category, seed_competitors):
    config = {
        "category": category,
        "seed_competitors": seed_competitors,
        "created_at": "2026-01-01"
    }
    
    with open("market_config.json", "w") as f:
        json.dump(config, f, indent=2)

def load_market_config():
    if not os.path.exists("market_config.json"):
        raise FileNotFoundError("market_config.json not found. Configure market first.")
    
    with open("market_config.json", "r") as f:
        return json.load(f)