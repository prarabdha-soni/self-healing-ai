from __future__ import annotations

from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class QueryRequest(BaseModel):
    query: str
    system_prompt: Optional[str] = None
    task_type: str = "general"


class LLMResponse(BaseModel):
    query_id: UUID = Field(default_factory=uuid4)
    model: str
    response: str
    tokens_used: int
    latency_ms: float
    cost_usd: float
    quality_score: Optional[float] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class EvalDimensions(BaseModel):
    accuracy: float = Field(ge=0, le=10)
    relevance: float = Field(ge=0, le=10)
    coherence: float = Field(ge=0, le=10)
    completeness: float = Field(ge=0, le=10)
    hallucination_risk: float = Field(ge=0, le=10)


class EvalResult(BaseModel):
    query_id: UUID
    judge_model: str
    score: float = Field(ge=0, le=10)
    reasoning: str
    dimensions: EvalDimensions


class HealingEvent(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    trigger_score: float
    prompt_before: str
    prompt_after: str
    score_before: float
    score_after: float
    healed_at: datetime = Field(default_factory=datetime.utcnow)
    success: bool


class SystemHealth(BaseModel):
    total_queries: int
    avg_quality: float
    healing_events_today: int
    current_prompt_version: int
    cost_saved_usd: float
