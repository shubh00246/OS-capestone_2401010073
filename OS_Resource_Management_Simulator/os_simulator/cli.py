"""Integrated menu-driven application."""
import json, logging
from pathlib import Path
from .scheduling import Process, fcfs, sjf_non_preemptive, round_robin, priority_non_preemptive
from .memory import allocate
from .deadlock import bankers_safety
from .disk import schedule
from .reporting import performance_summary, write_csv

ROOT = Path(__file__).resolve().parent.parent
logging.basicConfig(filename=ROOT/"activity.log", level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(message)s")

def load_sample():
    with open(ROOT/"data"/"sample_input.json", encoding="utf-8") as f: return json.load(f)

def show_schedule():
    data = load_sample()
    ps = [Process(**p) for p in data["processes"]]
    results = {
        "FCFS": fcfs(ps), "SJF": sjf_non_preemptive(ps),
        "Priority": priority_non_preemptive(ps),
        "Round Robin": round_robin(ps, data["quantum"])
    }
    print(performance_summary(results))
    for name, result in results.items():
        print(f"\n{name} Gantt trace: " + " | ".join(f"{p}[{s}-{e}]" for p,s,e in result["timeline"]))
    rows = [{"algorithm": n, "average_waiting": r["average_waiting"],
             "average_turnaround": r["average_turnaround"]} for n,r in results.items()]
    write_csv(rows, ROOT/"evidence"/"scheduling_comparison.csv")
    logging.info("CPU scheduling comparison completed and CSV exported.")

def show_memory():
    d = load_sample()["memory"]
    for strategy in ("first", "best", "worst"):
        result = allocate(d["blocks"], d["requests"], strategy)
        print(f"\n{strategy.upper()} FIT: {result['allocated_count']}/{len(d['requests'])} requests allocated")
        for row in result["allocations"]: print(row)
    logging.info("Memory allocation comparison completed.")

def show_deadlock():
    d = load_sample()["banker"]
    result = bankers_safety(d["available"], d["allocation"], d["maximum"])
    print("\nBanker's Algorithm:", "SAFE" if result["safe"] else "UNSAFE")
    print("Safe sequence:", " -> ".join(result["sequence"]) if result["safe"] else "None")
    print("Need matrix:", result["need"])
    logging.info("Banker's safety check completed.")

def show_disk():
    d = load_sample()["disk"]
    for algo in ("fcfs", "sstf", "scan", "cscan"):
        r = schedule(d["requests"], d["head"], d["disk_size"], d["direction"], algo)
        print(f"{algo.upper():<6} order={r['order']} movement={r['total_head_movement']}")
    logging.info("Disk scheduling comparison completed.")

def main():
    actions = {"1": ("CPU Scheduling", show_schedule), "2": ("Memory Management", show_memory),
               "3": ("Deadlock Management", show_deadlock), "4": ("Disk Scheduling", show_disk)}
    while True:
        print("\n" + "="*54 + "\n OS RESOURCE MANAGEMENT SIMULATOR\n" + "="*54)
        for k,(label,_) in actions.items(): print(f"{k}. {label}")
        print("5. Run all modules\n0. Exit")
        choice = input("Select an option: ").strip()
        if choice == "0": print("Exiting simulator. Goodbye."); break
        if choice == "5":
            for _, fn in actions.values(): fn()
        elif choice in actions: actions[choice][1]()
        else: print("Invalid option. Enter 0-5.")
        input("\nPress Enter to return to the main menu...")
if __name__ == "__main__": main()
