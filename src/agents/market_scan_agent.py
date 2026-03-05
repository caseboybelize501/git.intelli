import asyncio
from src.scanners.github_market_scanner import GitHubMarketScanner

class MarketScanAgent:
    def __init__(self):
        self.github_scanner = GitHubMarketScanner()
    
    async def run(self):
        print("Market scan agent running...")
        
        # Get category config
        from src.bootstrap.market_config import load_market_config
        config = load_market_config()
        
        # Scan GitHub for repos matching category signals
        results = await self.github_scanner.scan_category_repos(config["category"])
        
        return {
            "category": config["category"],
            "repos": results,
            "timestamp": "2026-01-01T00:00:00Z"
        }