"""Human-readable reports and CSV export."""
import csv
from pathlib import Path

def write_csv(rows, path):
    if not rows: raise ValueError("No rows to export.")
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader(); writer.writerows(rows)

def performance_summary(results):
    lines = ["CPU SCHEDULING COMPARISON", "="*28,
             f"{'Algorithm':<18}{'Avg waiting':>14}{'Avg turnaround':>18}"]
    for name, data in results.items():
        lines.append(f"{name:<18}{data['average_waiting']:>14.2f}{data['average_turnaround']:>18.2f}")
    return "\n".join(lines)
