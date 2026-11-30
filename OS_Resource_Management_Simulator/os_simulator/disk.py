"""Disk head scheduling algorithms."""
def schedule(requests, head, disk_size=200, direction="right", algorithm="fcfs"):
    if disk_size <= 0 or not 0 <= head < disk_size:
        raise ValueError("Head must be within a positive disk size.")
    if any(not isinstance(x, int) or x < 0 or x >= disk_size for x in requests):
        raise ValueError("Every track must be within disk bounds.")
    pending = requests[:]; order = []; movement = 0; current = head
    def visit(track):
        nonlocal current, movement
        movement += abs(current-track); current = track; order.append(track)
    if algorithm == "fcfs":
        for x in pending: visit(x)
    elif algorithm == "sstf":
        while pending:
            x = min(pending, key=lambda v: (abs(v-current), v))
            pending.remove(x); visit(x)
    elif algorithm in {"scan", "cscan"}:
        if direction not in {"left", "right"}: raise ValueError("Direction must be left or right.")
        left = sorted([x for x in pending if x < head], reverse=True)
        right = sorted([x for x in pending if x >= head])
        if direction == "right":
            for x in right: visit(x)
            if algorithm == "scan":
                if current != disk_size-1: visit(disk_size-1)
            elif left:
                if current != disk_size-1: visit(disk_size-1)
                visit(0)
            for x in (left if algorithm == "scan" else sorted(left)): visit(x)
        else:
            for x in left: visit(x)
            if algorithm == "scan":
                if current != 0: visit(0)
            elif right:
                if current != 0: visit(0)
                visit(disk_size-1)
            for x in (right if algorithm == "scan" else sorted(right, reverse=True)): visit(x)
    else: raise ValueError("Algorithm must be fcfs, sstf, scan, or cscan.")
    return {"algorithm": algorithm, "initial_head": head, "order": order,
            "total_head_movement": movement, "average_movement": round(movement/len(requests), 2) if requests else 0}
