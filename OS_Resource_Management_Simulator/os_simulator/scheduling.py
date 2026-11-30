"""CPU scheduling algorithms and performance metrics."""
from dataclasses import dataclass

@dataclass
class Process:
    pid: str
    arrival: int
    burst: int
    priority: int = 0

def _metrics(processes, completion):
    rows, total_wait, total_tat = [], 0, 0
    for p in processes:
        tat = completion[p.pid] - p.arrival
        wait = tat - p.burst
        total_wait += wait
        total_tat += tat
        rows.append({"pid": p.pid, "completion": completion[p.pid],
                     "turnaround": tat, "waiting": wait})
    n = len(processes)
    return {"processes": rows, "average_waiting": round(total_wait/n, 2),
            "average_turnaround": round(total_tat/n, 2),
            "completion": completion}

def fcfs(processes):
    ps = sorted(processes, key=lambda p: (p.arrival, p.pid))
    t, completion, timeline = 0, {}, []
    for p in ps:
        start = max(t, p.arrival)
        if start > t: timeline.append(("IDLE", t, start))
        timeline.append((p.pid, start, start+p.burst))
        t = start+p.burst
        completion[p.pid] = t
    result = _metrics(ps, completion); result["timeline"] = timeline
    return result

def sjf_non_preemptive(processes):
    pending = list(processes); t = 0; completion = {}; timeline = []
    while pending:
        ready = [p for p in pending if p.arrival <= t]
        if not ready:
            nxt = min(p.arrival for p in pending)
            timeline.append(("IDLE", t, nxt)); t = nxt
            ready = [p for p in pending if p.arrival <= t]
        p = min(ready, key=lambda x: (x.burst, x.arrival, x.pid))
        timeline.append((p.pid, t, t+p.burst)); t += p.burst
        completion[p.pid] = t; pending.remove(p)
    result = _metrics(processes, completion); result["timeline"] = timeline
    return result

def priority_non_preemptive(processes):
    pending = list(processes); t = 0; completion = {}; timeline = []
    while pending:
        ready = [p for p in pending if p.arrival <= t]
        if not ready:
            nxt = min(p.arrival for p in pending)
            timeline.append(("IDLE", t, nxt)); t = nxt
            ready = [p for p in pending if p.arrival <= t]
        p = min(ready, key=lambda x: (x.priority, x.arrival, x.pid))
        timeline.append((p.pid, t, t+p.burst)); t += p.burst
        completion[p.pid] = t; pending.remove(p)
    result = _metrics(processes, completion); result["timeline"] = timeline
    return result

def round_robin(processes, quantum):
    if quantum <= 0: raise ValueError("Time quantum must be greater than zero.")
    ps = sorted(processes, key=lambda p: (p.arrival, p.pid))
    remaining = {p.pid: p.burst for p in ps}
    completion, timeline, queue = {}, [], []
    t, i = 0, 0
    while i < len(ps) or queue:
        if not queue and i < len(ps) and t < ps[i].arrival:
            timeline.append(("IDLE", t, ps[i].arrival)); t = ps[i].arrival
        while i < len(ps) and ps[i].arrival <= t:
            queue.append(ps[i]); i += 1
        p = queue.pop(0)
        run = min(quantum, remaining[p.pid])
        timeline.append((p.pid, t, t+run)); t += run
        remaining[p.pid] -= run
        while i < len(ps) and ps[i].arrival <= t:
            queue.append(ps[i]); i += 1
        if remaining[p.pid] > 0: queue.append(p)
        else: completion[p.pid] = t
    result = _metrics(ps, completion); result["timeline"] = timeline
    return result
