"""Contiguous memory allocation strategies."""
def allocate(blocks, requests, strategy="first"):
    if any(not isinstance(x, int) or x <= 0 for x in blocks + requests):
        raise ValueError("Block sizes and requests must be positive integers.")
    if strategy not in {"first", "best", "worst"}:
        raise ValueError("Strategy must be first, best, or worst.")
    remaining = list(blocks); rows = []
    for idx, size in enumerate(requests, 1):
        candidates = [i for i, free in enumerate(remaining) if free >= size]
        chosen = None
        if candidates:
            if strategy == "first": chosen = candidates[0]
            elif strategy == "best": chosen = min(candidates, key=lambda i: remaining[i])
            else: chosen = max(candidates, key=lambda i: remaining[i])
        if chosen is None:
            rows.append({"process": f"P{idx}", "request": size, "block": None,
                         "allocated": False, "fragment": None})
        else:
            before = remaining[chosen]
            remaining[chosen] -= size
            rows.append({"process": f"P{idx}", "request": size, "block": chosen+1,
                         "allocated": True, "fragment": remaining[chosen]})
    return {"strategy": strategy, "allocations": rows, "remaining_blocks": remaining,
            "allocated_count": sum(r["allocated"] for r in rows)}
