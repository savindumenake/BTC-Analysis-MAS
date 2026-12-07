# BTC Analysis MAS — Technical report

## 1. Introduction
The system illustrates how specialized analysis components combine information about Bitcoin and how simplified interacting agents revise beliefs. It is an academic, paper-only application; it does not claim reliable investment performance.

## 2. Objectives and scope
Provide a three-horizon market dashboard, observable analysis execution, and reproducible controlled MAS experiments. Preserve independence from the pre-existing industry project. No exchange credentials, real orders, or Telegram alerts are required.

## 3. Design
The FastAPI service serves an HTML/JavaScript dashboard. Public market data enters a six-stage LangGraph pipeline: feature preparation, pattern analysis, ML/SHAP, sentiment, debate/memory, and risk evaluation. SQLite ledgers are separated by horizon. The live graph is sequential and centralized. The independent MAS laboratory uses three locally stateful agents and a synchronous round scheduler. Its results never change the market pipeline or paper ledger.

## 4. Experimental method
Each peer sends its belief to available neighbors. The updated belief is 70% of its prior belief plus 30% of the mean incoming proposals. Four rounds are executed. The collective score is the trust-weighted mean of active beliefs. Scores at or above 60% are BULLISH; at or below 40% are BEARISH; otherwise HOLD. These labels are illustrative, not probabilities of market outcomes.

| Experiment | Evidence to inspect |
|---|---|
| Agreement | Proposal exchanges and collective output |
| Negotiation | Decreasing belief spread over rounds |
| Threshold sensitivity | HOLD to BULLISH for a one-percentage-point perturbation |
| Agent failure | Prediction unavailable from round two; remaining peer link |
| Adaptation | Fictional feedback changes local trust and beliefs |

The adaptation rule uses absolute error against a fictional observed outcome, with trust bounded below by 0.1 and belief revised toward feedback. Comparison uses identical initial inputs with learning disabled.

## 5. Evaluation
The original migrated baseline passed 32 tests in 20.25 seconds at commit 920eeab. User-provided browser evidence confirms live dashboard output, six completed node stages, negotiation, adaptation and agreement results. In the observed adaptation example, collective belief with learning was 51.56% versus 58.33% without learning. The user-reported local regression result is 44 passed in 15.73 seconds, with no failures. Remaining browser scenario screenshots must still be recorded before submission; expected outputs are not reported as observed results.

## 6. Limitations
The experimental network is a simplified centralized simulation of peer exchanges, not a deployed distributed autonomous system. Collective aggregation illustrates a group outcome rather than demonstrating strong emergence. Threshold crossing is an analogy for sensitivity, not chaotic dynamics. Synthetic scenarios are not empirical Bitcoin predictions. The original market algorithms predate the assignment and were reused independently. The official marking rubric has not been verified.

## 7. Conclusion
The project provides an observable analysis workflow and controlled teaching experiments. Its academic claims must remain within the demonstrated evidence and the limitations above.
