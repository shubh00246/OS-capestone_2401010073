"""Banker's safety algorithm for deadlock avoidance."""
def bankers_safety(available, allocation, maximum):
    n, m = len(allocation), len(available)
    if len(maximum) != n or any(len(r) != m for r in allocation + maximum):
        raise ValueError("Allocation/maximum matrices must have matching dimensions.")
    if any(available[j] < 0 for j in range(m)):
        raise ValueError("Available resources cannot be negative.")
    need = [[maximum[i][j] - allocation[i][j] for j in range(m)] for i in range(n)]
    if any(x < 0 for row in need for x in row):
        raise ValueError("Maximum claim cannot be below current allocation.")
    work = available[:]; finish = [False]*n; sequence = []
    changed = True
    while changed:
        changed = False
        for i in range(n):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):
                work = [work[j] + allocation[i][j] for j in range(m)]
                finish[i] = True; sequence.append(f"P{i}")
                changed = True
    return {"safe": all(finish), "sequence": sequence,
            "need": need, "unfinished": [f"P{i}" for i, done in enumerate(finish) if not done]}

def request_resources(pid, request, available, allocation, maximum):
    if pid < 0 or pid >= len(allocation): raise ValueError("Invalid process index.")
    need = [maximum[pid][j] - allocation[pid][j] for j in range(len(available))]
    if any(request[j] > need[j] for j in range(len(available))):
        return {"granted": False, "reason": "Request exceeds declared maximum need."}
    if any(request[j] > available[j] for j in range(len(available))):
        return {"granted": False, "reason": "Resources are not currently available."}
    new_avail = [available[j]-request[j] for j in range(len(available))]
    new_alloc = [r[:] for r in allocation]
    for j in range(len(available)): new_alloc[pid][j] += request[j]
    safe = bankers_safety(new_avail, new_alloc, maximum)
    return {"granted": safe["safe"], "reason": "Safe state." if safe["safe"] else "Would create an unsafe state.",
            "safety": safe}
