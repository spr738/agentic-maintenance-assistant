"""Bounded agent workflow for fictional equipment maintenance records."""
import re
from dataclasses import dataclass, asdict

GUIDES = [
    {"id": "M01", "keywords": {"vibration", "motor", "bearing"},
     "action": "Request a qualified inspection of the motor and its bearings."},
    {"id": "M02", "keywords": {"temperature", "pump", "heat"},
     "action": "Request a qualified review of the pump temperature history."},
    {"id": "M03", "keywords": {"pressure", "compressor"},
     "action": "Request a qualified review of the compressor pressure history."},
]


@dataclass
class Plan:
    asset: str
    observations: list
    references: list
    recommendations: list
    priority: str
    trace: list
    status: str = "pending human review"


def plan(asset, observations):
    if not isinstance(asset, str) or not asset.strip():
        raise ValueError("Asset name is required")
    if not isinstance(observations, list) or not observations or not all(
            isinstance(o, str) and o.strip() for o in observations):
        raise ValueError("Provide a nonempty list of observations")
    words = set(re.findall(r"[a-z]+", " ".join([asset, *observations]).lower()))
    trace = ["Planner recorded observations"]
    ranked = sorted(((len(words & g["keywords"]), g) for g in GUIDES),
                    key=lambda x: (-x[0], x[1]["id"]))
    matches = [g for score, g in ranked if score > 0]
    trace.append(f"Retriever selected {len(matches)} guide(s)")
    urgent = bool(words & {"critical", "smoke", "overheat"})
    priority = "urgent human review" if urgent else "standard human review"
    actions = [g["action"] for g in matches] or ["Request a qualified review of the observations."]
    trace.append("Reviewer gate requires a human decision")
    return Plan(asset.strip(), observations, [g["id"] for g in matches], actions, priority, trace)


def review(proposal, decision, note):
    if proposal.status != "pending human review":
        raise ValueError("Proposal already reviewed")
    if decision not in {"approved", "rejected"}:
        raise ValueError("Choose approved or rejected")
    if not isinstance(note, str) or not note.strip():
        raise ValueError("A reviewer note is required")
    return {**asdict(proposal), "status": decision, "review_note": note.strip()}
