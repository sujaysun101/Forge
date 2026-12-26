
"""Project burndown from task points."""
def burndown(total_points, completed_by_day):
    remaining=[]; done=0
    for c in completed_by_day:
        if c<0: raise ValueError("completed points must be non-negative")
        done+=c; remaining.append(max(total_points-done,0))
    return remaining
def projected_finish(total_points, completed_by_day):
    if not completed_by_day or sum(completed_by_day)<=0: return None
    rate=sum(completed_by_day)/len(completed_by_day)
    left=total_points-sum(completed_by_day)
    return 0 if left<=0 else -(-left//rate)
