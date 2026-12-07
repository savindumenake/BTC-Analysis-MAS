"""Deterministic, isolated agent-interaction laboratory. No market orders or persistence."""
from dataclasses import dataclass
from math import isfinite

SCENARIOS = {
    "agreement": (0.66, 0.71, 0.64),
    "conflict": (0.83, 0.24, 0.58),
    "sensitivity": (0.588, 0.60, 0.61),
    "agent_failure": (0.72, 0.65, 0.69),
    "adaptation": (0.78, 0.35, 0.62),
}

@dataclass
class Agent:
    name: str
    belief: float
    trust: float = 1.0
    active: bool = True

    def proposal(self):
        return self.belief

    def revise(self, messages):
        peers = [m["value"] for m in messages if m["sender"] != self.name]
        if peers:
            self.belief = 0.7 * self.belief + 0.3 * sum(peers) / len(peers)

    def learn(self, observed):
        error = abs(self.belief - observed)
        self.trust = max(0.1, 1.0 - error)
        self.belief = 0.8 * self.belief + 0.2 * observed

def run_network(scenario, perturbation=0.0, learn=True):
    if scenario not in SCENARIOS:
        raise ValueError("Unknown scenario")
    if not isfinite(perturbation) or abs(perturbation) > 0.05:
        raise ValueError("Perturbation must be between -0.05 and 0.05")
    agents = [Agent(name, value) for name, value in zip(
        ("Pattern", "Prediction", "Sentiment"), SCENARIOS[scenario])]
    agents[0].belief += perturbation
    messages, history, changes = [], [], []
    initial = {a.name: a.belief for a in agents}
    for step in range(1, 5):
        if scenario == "agent_failure" and step == 2:
            agents[1].active = False
            changes.append({"round": step, "event": "Prediction unavailable; remaining peers redistribute communication"})
        active = [a for a in agents if a.active]
        # Each peer discovers currently available neighbors; no assigned leader.
        proposals = [{"round": step, "sender": a.name, "receiver": b.name,
                      "type": "PROPOSE", "value": a.proposal()}
                     for a in active for b in active if a is not b]
        messages.extend(proposals)
        for a in active:
            previous = a.belief
            a.revise([m for m in proposals if m["receiver"] == a.name])
            messages.append({"round": step, "sender": a.name, "receiver": "peers",
                             "type": "REVISE", "value": a.belief, "previous": previous})
        if scenario == "adaptation" and step == 2 and learn:
            # Fictional observed outcome, not future market information.
            for a in active:
                before = a.trust
                a.learn(0.25)
                changes.append({"round": step, "event": a.name + " updated trust from feedback",
                                "before": before, "after": a.trust})
        aggregate = sum(a.belief * a.trust for a in active) / sum(a.trust for a in active)
        history.append({"round": step, "collective": aggregate,
                        "spread": max(a.belief for a in active) - min(a.belief for a in active),
                        "beliefs": {a.name: a.belief for a in active},
                        "active": [a.name for a in active]})
    score = history[-1]["collective"]
    return {"initial": initial, "messages": messages, "history": history, "changes": changes,
            "agents": [{"name": a.name, "belief": a.belief, "trust": a.trust, "active": a.active} for a in agents],
            "collective": score, "decision": "BULLISH" if score >= 0.60 else "BEARISH" if score <= 0.40 else "HOLD"}

def demonstrate(scenario, perturbation=0.01):
    baseline = run_network(scenario, 0.0)
    comparison = run_network(scenario, perturbation, learn=scenario != "adaptation")
    # In adaptation scenario compare learning with learning disabled at identical input.
    if scenario == "adaptation":
        comparison = run_network(scenario, 0.0, learn=False)
    return {"scenario": scenario, "synthetic": True, "baseline": baseline,
            "comparison": comparison, "perturbation": 0.0 if scenario == "adaptation" else perturbation,
            "comparison_kind": "learning_disabled" if scenario == "adaptation" else "input_perturbation",
            "decision_changed": baseline["decision"] != comparison["decision"],
            "score_delta": comparison["collective"] - baseline["collective"]}
