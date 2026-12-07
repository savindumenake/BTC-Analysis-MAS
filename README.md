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

Open http://127.0.0.1:8000. The dashboard automatically runs a live scan when opened. Use Live Rescan to retry or refresh analysis. Scans can update existing simulated positions but never open a new one; the explicit Paper Trade action requires an approved risk decision. This requires network access and trains missing local models. No exchange credentials are needed. Dashboard CDN assets and live charts also require internet access. Offline synthetic test fixtures are isolated from runtime data. The MAS Experiment Laboratory runs synthetic scenarios without market access; dashboard CDN assets still require internet.

## Status
- Source migration and independent Git history complete.
- Baseline: 32 tests passed locally (20.25 seconds) at commit 920eeab.
- Browser evidence confirms market dashboard loading, six completed execution stages, negotiation and adaptation laboratory scenarios, and percentage-based results.
- Five synthetic MAS experiments and an actual LangGraph execution monitor are implemented; the complete local regression passed 44/44 tests in 15.73 seconds (user-reported terminal output). Final browser checks remain pending.

Existing analysis algorithms and dashboard predate the assignment and were reused as standalone copies.

## MAS experiment laboratory

The independent lab uses three peer agents with local beliefs, pairwise proposals and synchronous revision rounds. A read-only GET /api/v1/mas-lab endpoint returns messages, rounds, collective outcomes, active peers and feedback updates. Use the dashboard to compare agreement, conflict, threshold sensitivity, agent failure and adaptation. The aggregate is an emergent collective output in a simplified model; threshold sensitivity is a pedagogical butterfly-effect analogy, not proof of chaos. Agent-failure behavior illustrates local peer reconfiguration, not decentralized operation of the production LangGraph workflow. Adaptation uses fictional outcome feedback. No experiment updates trading decisions, databases or models.

Existing live workflow separately records six actual node completions and declared shared-state dependencies. Final regression passed; remaining browser checks are pending. See the submission checklist below.

See [Academic demonstration guide](docs/ACADEMIC_GUIDE.md) for architecture, scenario procedure, expected evidence and limitations.

## Submission checklist

- [x] Run the complete test suite and record the actual result: 44 passed in 15.73 seconds.
- [ ] Check automatic scan, manual retry, six-stage trace and explicit paper-trade gate.
- [ ] Run all five laboratory scenarios and capture graphs and messages.
- [ ] Compare the implementation against the official assignment instructions.
- [ ] Review [academic guide](docs/ACADEMIC_GUIDE.md) and [technical report](docs/TECHNICAL_REPORT.md).
