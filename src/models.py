from pydantic import BaseModel
from typing import List, Optional

class SystemProfile(BaseModel):
    models: List[dict]
    inference_servers: List[str]
    tools: dict
    ports: List[int]

class MarketConfig(BaseModel):
    category: str
    seed_competitors: List[str]
    created_at: str

class RepoProfile(BaseModel):
    repo_name: str
    stack_fingerprint: List[str]
    star_velocity: int
    contributor_count: int
    last_commit_cadence: str
    url: str
    score: int

class CompetitorProfile(BaseModel):
    name: str
    features: List[str]
    pricing_model: str
    target_segment: str
    tech_stack: List[str]
    team_size_signals: int

class Signal(BaseModel):
    title: str
    points: int
    comments: int
    url: str
    timestamp: str
    score: int

class Forecast(BaseModel):
    forecast_horizon_months: int
    top_threats: List[dict]
    feature_gaps_becoming_table_stakes: List[str]
    emerging_entrants: List[dict]
    confidence: float
    memory_signals_used: List[str]