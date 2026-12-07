# BTC Analysis MAS

CM 3630 – Multi-Agent Systems academic project. Independent Bitcoin market analysis and paper trading only. No live orders, shared databases, production credentials or synchronization with the industry repository.

## Setup (Windows Git Bash)

Use Python 3.12; Python 3.14 is incompatible with the resolved pandas-ta/Numba dependency.

```bash
py -3.12 -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
python -m pytest -q
python -m uvicorn src.api.server:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000. On a fresh installation, click Live Rescan to initialize public Binance candles. This requires network access and trains missing local models. No exchange credentials are needed. Dashboard CDN assets and live charts also require internet access. Offline synthetic test fixtures are isolated from runtime data; an offline demonstration mode is still planned.

## Status
- Source migration and independent Git history complete.
- Baseline: 32 tests passed locally (20.25 seconds) at commit 920eeab.
- Runtime startup changes after that baseline still require testing.
- MAS communication, coordination, negotiation, emergent properties, butterfly effect, self-organization and adaptation remain academic evaluation targets; not all are implemented or validated.

Existing analysis algorithms and dashboard predate the assignment and were reused as standalone copies.
