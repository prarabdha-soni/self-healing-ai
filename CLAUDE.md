# Self-Healing AI System — CLAUDE.md

## Project
Self-healing LLM system that monitors response quality, detects degradation,
mutates prompts automatically, and heals without human intervention.

## Tech Stack
- Python 3.12, FastAPI, async/await throughout
- DeepSeek API (primary LLM) + Claude API (judge/fallback)
- SQLite for dev (no paid DB needed), PostgreSQL-ready schema
- Redis mock via fakeredis (no paid Redis needed)
- Prometheus metrics via prometheus-client
- Next.js 14 frontend (dashboard)
- Docker Compose for local dev

## APIs Available
- DeepSeek: use DEEPSEEK_API_KEY env var, base_url=https://api.deepseek.com
- Claude: use ANTHROPIC_API_KEY env var
- DeepSeek models: deepseek-chat (V3), deepseek-reasoner (R1)

## Rules — never break these
- Never use paid services without a mock fallback
- Every LLM call must log: model, tokens, latency_ms, cost_usd, quality_score
- All async — no blocking calls anywhere
- Type hints on every function
- Every file under 200 lines — split if larger
- Use Pydantic v2 for all data models
- pytest for all tests, aim >80% coverage on core modules

## Project Structure
self-healing-ai/
├── CLAUDE.md
├── backend/
│   ├── main.py           # FastAPI app
│   ├── models.py         # Pydantic models
│   ├── database.py       # SQLite/SQLAlchemy
│   ├── llm/
│   │   ├── router.py     # Model selection
│   │   ├── caller.py     # API calls
│   │   └── judge.py      # LLM-as-judge eval
│   ├── healing/
│   │   ├── monitor.py    # Quality monitoring
│   │   ├── mutator.py    # Prompt mutation
│   │   └── healer.py     # Orchestrator
│   └── metrics.py        # Prometheus
├── frontend/             # Next.js dashboard
├── tests/
└── docker-compose.yml

## Commands
- Start backend: uvicorn backend.main:app --reload
- Run tests: pytest tests/ -v
- Check types: mypy backend/
