"""Summarize a blocker board by age and owner."""
from dataclasses import dataclass
from datetime import date

@dataclass(frozen=True)
class Blocker:
    title: str
    owner: str
    opened: date
    severity: str = "medium"  # low|medium|high|critical

def age_days(blocker, today):
    return max(0, (today - blocker.opened).days)

def age_bucket(days):
    if days <= 2: return "fresh"
    if days <= 7: return "week"
    if days <= 30: return "month"
    return "stale"

def by_owner(blockers):
    out = {}
    for b in blockers: out[b.owner] = out.get(b.owner, 0) + 1
    return dict(sorted(out.items()))

def by_bucket(blockers, today):
    out = {}
    for b in blockers:
        k = age_bucket(age_days(b, today)); out[k] = out.get(k, 0) + 1
    return out

def summarize(blockers, today):
    blockers = list(blockers)
    ages = [age_days(b, today) for b in blockers]
    return {
        "total": len(blockers),
        "by_owner": by_owner(blockers),
        "by_bucket": by_bucket(blockers, today),
        "oldest_days": max(ages) if ages else 0,
        "critical": sum(1 for b in blockers if b.severity == "critical"),
        "stale_titles": sorted(b.title for b in blockers if age_bucket(age_days(b, today)) == "stale"),
    }
