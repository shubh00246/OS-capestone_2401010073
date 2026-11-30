# OS Resource Management Simulator

A menu-driven Python application demonstrating four integrated operating-system resource-management areas: CPU scheduling, memory allocation, deadlock avoidance, and disk scheduling.

## Requirements
- Python 3.9 or later
- No third-party packages required

## Run
Open a terminal in this folder and execute:

```bash
python main.py
```

Choose:
1. CPU Scheduling
2. Memory Management
3. Deadlock Management
4. Disk Scheduling
5. Run all modules
0. Exit

## Project structure
```text
OS_Resource_Management_Simulator/
├── main.py
├── os_simulator/
│   ├── scheduling.py
│   ├── memory.py
│   ├── deadlock.py
│   ├── disk.py
│   ├── reporting.py
│   └── cli.py
├── data/sample_input.json
├── tests/test_algorithms.py
├── evidence/
└── README.md
```

## Algorithms
- CPU: FCFS, non-preemptive SJF, non-preemptive Priority (smaller number = higher priority), Round Robin.
- Memory: First Fit, Best Fit, Worst Fit. Remaining space is tracked as a free block.
- Deadlock: Banker's safety algorithm and resource-request safety check.
- Disk: FCFS, SSTF, SCAN, C-SCAN. Tracks are numbered from 0 to disk_size - 1.

## Sample data
The application reads `data/sample_input.json`. Edit this file to experiment with other process, memory, resource, and disk workloads. Keep the JSON structure and numeric constraints valid.

## Tests
Run from the project root:

```bash
python -m unittest discover -s tests -v
```

## Outputs
- CPU comparison CSV: `evidence/scheduling_comparison.csv`
- Activity log: `activity.log` (created when the app runs)

## Notes
This is an educational simulator. It models scheduling and resource-management decisions; it does not change the host operating system's processes, memory, devices, or disk.
