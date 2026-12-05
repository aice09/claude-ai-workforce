"""SEO domain: metrics with provenance, findings, prioritized recommendations, backlog items.

Pure Python, no I/O. Every number the agent reports comes through `Metric`, which says
whether it was measured, is a third-party estimate, or could not be obtained.
"""
import datetime
from dataclasses import asdict, dataclass, field

MEASURED, ESTIMATE, UNAVAILABLE = "measured", "estimate", "unavailable"
PROVENANCE = {MEASURED, ESTIMATE, UNAVAILABLE}
CAPABILITIES = {"technical", "keywords", "content", "competitors", "backlinks", "analytics"}
STATUSES = ("proposed", "approved", "in_progress", "done", "rejected")
SEVERITIES = ("critical", "high", "medium", "low")


def now():
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()


@dataclass
class Metric:
    name: str
    value: object
    provenance: str
    source: str
    unit: str = ""
    note: str = ""

    def __post_init__(self):
        if self.provenance not in PROVENANCE:
            raise ValueError("provenance must be one of %s" % sorted(PROVENANCE))
        if self.provenance == UNAVAILABLE and self.value is not None:
            raise ValueError("an unavailable metric has no value")


@dataclass
class Finding:
    rule: str
    severity: str
    capability: str
    message: str
    url: str = ""
    evidence: str = ""

    def __post_init__(self):
        if self.severity not in SEVERITIES or self.capability not in CAPABILITIES:
            raise ValueError("bad severity or capability: %s/%s" % (self.severity, self.capability))


def score(impact, effort, urgency):
    """Priority score: impact and urgency raise it, effort lowers it. Each input is 1 (low) to 3 (high)."""
    for v in (impact, effort, urgency):
        if v not in (1, 2, 3):
            raise ValueError("impact, effort and urgency are 1, 2 or 3")
    return round(impact * urgency / effort, 2)


@dataclass
class BacklogItem:
    id: int
    title: str
    capability: str
    impact: int
    effort: int
    urgency: int
    evidence: str
    status: str = "proposed"
    requires_approval: bool = True     # publishing or changing a production site always does
    owner: str = ""
    created: str = field(default_factory=now)
    updated: str = field(default_factory=now)
    score: float = 0.0

    def __post_init__(self):
        if self.capability not in CAPABILITIES:
            raise ValueError("capability must be one of %s" % sorted(CAPABILITIES))
        if self.status not in STATUSES:
            raise ValueError("status must be one of %s" % (STATUSES,))
        if not self.evidence.strip():
            raise ValueError("every backlog item needs evidence")
        self.score = score(self.impact, self.effort, self.urgency)


def transition(item, status, approved_by=""):
    """Move a backlog item. Starting work on an item that needs approval requires a named approver."""
    if status not in STATUSES:
        raise ValueError("status must be one of %s" % (STATUSES,))
    if status in ("approved", "in_progress", "done") and item.requires_approval and item.status == "proposed" and not approved_by:
        raise ValueError("item %d needs the owner's approval first (pass --approved-by)" % item.id)
    item.status, item.updated = status, now()
    if approved_by:
        item.owner = item.owner or approved_by
    return item


def prioritize(items):
    """Highest score first; ties go to higher urgency, then lower id."""
    return sorted(items, key=lambda i: (-i.score, -i.urgency, i.id))


def envelope(command, target, status="ok", metrics=(), findings=(), data=None, errors=()):
    """The one structured result shape every command prints and stores."""
    return {"command": command, "target": target, "status": status, "generated_at": now(),
            "metrics": [asdict(m) for m in metrics], "findings": [asdict(f) for f in findings],
            "data": data, "errors": list(errors)}
