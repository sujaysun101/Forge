"""Milestone slip risk from task completion ratio."""
from dataclasses import dataclass

@dataclass
class Milestone:
    name: str
    total_tasks: int
    done_tasks: int
    days_total: int
    days_elapsed: int

def completion_ratio(m):
    if m.total_tasks <= 0:
        raise ValueError("milestone needs tasks")
    return m.done_tasks / m.total_tasks

def expected_ratio(m):
    if m.days_total <= 0:
        raise ValueError("milestone needs a duration")
    return min(m.days_elapsed, m.days_total) / m.days_total

def slip_risk(m):
    """expected minus actual completion, clamped to 0.0-1.0."""
    return round(max(0.0, min(1.0, expected_ratio(m) - completion_ratio(m))), 3)

def risk_band(m):
    risk = slip_risk(m)
    if risk >= 0.3:
        return "high"
    if risk >= 0.1:
        return "medium"
    return "low"

def riskiest(milestones):
    return sorted(milestones, key=lambda m: -slip_risk(m))
