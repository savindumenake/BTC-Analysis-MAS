# BTC Analysis MAS — Academic demonstration guide

## Objective
Illustrate collaborative Bitcoin analysis and demonstrate multi-agent concepts through controlled fictional experiments. The reused market-analysis engine and the independent experimental layer are distinct.

## Architecture
- Market data → feature preparation → pattern → prediction/SHAP → sentiment → debate/memory → risk gate → paper ledger.
- FastAPI serves the dashboard and read-only MAS laboratory endpoint.
- Laboratory: Pattern, Prediction and Sentiment peers exchange proposals and revise local beliefs synchronously. A scheduler runs four rounds; a weighted aggregation produces the collective result.
- The laboratory does not access market APIs, models or trading databases.

## Demonstration sequence
1. Launch the server using README instructions.
2. The dashboard starts a live scan automatically if internet is available; use Live Rescan to retry. Inspect the six completed nodes and their shared-state dependencies.
3. Run Communication & collective agreement. Inspect proposal messages, active network links and collective result.
4. Run Negotiation & disagreement. Verify disagreement decreases over rounds.
5. Run Butterfly effect with input change 0.01 (one percentage point). Expected baseline HOLD (59.93%) and perturbed BULLISH (60.27%).
6. Run Self-organization. Prediction becomes unavailable in round 2; final network shows two active peers.
7. Run Adaptation. Compare learning enabled and disabled, inspect trust changes. Previously observed browser evidence: 0.5156 vs 0.5833, both HOLD.
8. Run python -m pytest -q and capture the actual result. Recorded local result: 44 passed in 15.73 seconds.

## Concept mapping and limitations
Communication: actual proposal messages and declared live graph dependencies.
Coordination: synchronous peer rounds and centralized live orchestration.
Negotiation: simplified belief revision, not strategic bargaining.
Emergent property: aggregate group output, not proof of strong emergence.
Butterfly effect: threshold sensitivity analogy, not mathematical chaos.
Self-organization: simulated peer reconfiguration under a central scheduler.
Adaptation: local belief and trust updates using fictional feedback.
Autonomy: local agent rules and state within the scheduler; no independent deployment.
No live order execution, no validated financial prediction claims. Existing source algorithms predate the assignment. Verify against the official assignment rubric before submission.

## Presentation outline
Problem and scope; architecture; live analysis; five laboratory scenarios; test evidence; limitations and conclusions.
