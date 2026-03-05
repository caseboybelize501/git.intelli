# Git.Intelli

**Autonomous Competitive Intelligence Engine**

A system that monitors GitHub activity, Product Hunt launches, Hacker News Show HNs, and job postings to construct a live competitive landscape for any SaaS category.

## Features

- **GitHub Watcher**: Monitors target market's GitHub repositories
- **MarketScanAgent**: Identifies new entrants before they launch
- **CompetitorMapAgent**: Maps competitor features and strategies
- **FeatureGapAgent**: Detects feature gaps in your product
- **SignalDetectAgent**: Scores new launches by traction
- **ForecastAgent**: Generates 12-month competitive forecasts
- **AlertAgent**: Sends daily competitive signals alerts
- **LearnAgent**: Self-learning model that improves with each market cycle

## Architecture


STARTUP BOOTSTRAP (HARD PARAMS — ABSOLUTE FIRST):
┌───── PHASE 1 — LOCAL ASSET INVENTORY ─────┐
│ Walk C:\ D:\ → sha256 all model files      │
│ Probe inference servers                    │
│ Inventory python3/node/git                 │
│ Check httpx/playwright/beautifulsoup4      │
│ Netstat → active LISTEN ports              │
│ Write SystemProfile.json                   │
└─────────────────────────────────────────────┘

10-STAGE VALIDATION CYCLE:
┌─────── Stage 01 — GitHub Scan ───────┐
│ Category repos fetched, scored       │
├─────── Stage 02 — Competitor Map ─────┤
│ All seed competitors profiled        │
├─────── Stage 03 — Feature Extract ────┤
│ Competitor features extracted        │
├─────── Stage 04 — Gap Analysis ───────┤
│ Feature gaps identified + ranked     │
├─────── Stage 05 — HN Scan ────────────┤
│ Show HNs in category last 90d        │
├─────── Stage 06 — Traction Score ─────┤
│ All new entrants scored              │
├─────── Stage 07 — Forecast ───────────┤
│ 12-month competitive forecast gen    │
├─────── Stage 08 — Alert Config ───────┤
│ Daily digest armed + thresholds set  │
├─────── Stage 09 — Dashboard Deploy ───┤
│ Intel dashboard live on Pages        │
├─────── Stage 10 — Forecast Validate ──┤
│ Prior forecasts scored vs reality    │
└───────────────────────────────────────┘

## Stack

- Orchestrator: Python (FastAPI + asyncio)
- GitHub scan: httpx (GitHub REST API, rate-limit aware)
- HN scan: httpx (Algolia HN API)
- PH scan: playwright (headless, sandboxed)
- Feature extract: LLM via SystemProfile.inference_config
- Forecast: LLM (structured JSON output, T=0.4)
- Alert delivery: Resend email + optional Slack webhook
- Intel dashboard: Next.js static → GitHub Pages (free)
- RAG memory: ChromaDB (market signals + forecast outcomes)
- Competitor graph: Neo4j (competitor → feature → market_segment)
- Signal predictor: sklearn (early_signal → 12mo_outcome)
- Payment: Stripe (free: 3 competitors | paid: full market)

## Installation

bash
# Clone the repository
$ git clone https://github.com/caseboybelize501/git.intelli.git

# Install dependencies
$ pip install -r requirements.txt

# Run the application
$ python src/main.py


## Endpoints

- `GET /api/system/profile` → SystemProfile
- `POST /api/market/configure` → { category, seed_competitors }
- `GET /api/market/landscape` → current competitor map
- `GET /api/market/gaps` → feature gap analysis
- `GET /api/signals/feed` → recent competitive signals
- `GET /api/forecast/current` → latest 12-month forecast
- `GET /api/forecast/accuracy` → historical forecast validation
- `GET /api/memory/signals` → signal pattern library
- `GET /api/memory/forecasts` → validated forecast history
- `POST /api/payments/subscribe` → Stripe checkout
- `GET /health` → { competitors_tracked, signals_processed_today, forecast_accuracy_90d, memory_hit_rate }

## License

MIT