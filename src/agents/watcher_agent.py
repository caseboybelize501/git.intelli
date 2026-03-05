import asyncio
from src.scanners.github_market_scanner import GitHubMarketScanner
from src.scanners.hn_scanner import HNScanner
from src.scanners.ph_scanner import PHScanner

class WatcherAgent:
    def __init__(self):
        self.github_scanner = GitHubMarketScanner()
        self.hn_scanner = HNScanner()
        self.ph_scanner = PHScanner()
    
    async def run(self):
        print("Watcher agent running...")
        
        # Scan GitHub for category repos
        github_results = await self.github_scanner.scan_category_repos()
        
        # Scan HN for Show HNs
        hn_results = await self.hn_scanner.scan_show_hns()
        
        # Scan Product Hunt
        ph_results = await self.ph_scanner.scan_product_hunt()
        
        return {
            "github": github_results,
            "hn": hn_results,
            "ph": ph_results
        }