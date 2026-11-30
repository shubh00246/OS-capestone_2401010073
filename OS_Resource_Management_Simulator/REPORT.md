# Operating System Resource Management Simulator
## Project Report

### 1. Abstract
This project is an integrated, menu-driven simulator that demonstrates how an operating system manages CPU time, main-memory allocation, shared resources, and disk I/O requests. The system is implemented in Python using independent modules connected through one command-line interface.

### 2. Objectives
- Implement and compare common CPU scheduling algorithms.
- Demonstrate contiguous memory allocation strategies.
- Detect whether a resource-allocation state is safe using Banker's Algorithm.
- Compare disk-head scheduling policies.
- Produce measurable outputs, CSV evidence, logs, and automated tests.

### 3. System Design
The application is divided into five logical layers:
1. **Interface:** `cli.py` provides a single menu and coordinates modules.
2. **CPU scheduling:** `scheduling.py` calculates completion, waiting, and turnaround times.
3. **Memory management:** `memory.py` allocates requests to free blocks.
4. **Deadlock management:** `deadlock.py` calculates the Need matrix and searches for a safe sequence.
5. **Disk and reporting:** `disk.py` calculates head movement; `reporting.py` exports comparison data.

Input is stored in JSON so the same dataset can be reused. Each module returns structured dictionaries, allowing the interface and tests to reuse the same functions.

### 4. Algorithms and Metrics
**CPU scheduling:** FCFS, non-preemptive SJF, non-preemptive Priority, and Round Robin. Waiting time = turnaround time - burst time. Turnaround time = completion time - arrival time.

**Memory:** First Fit selects the first adequate block; Best Fit selects the smallest adequate block; Worst Fit selects the largest adequate block. The unallocated remainder stays available for later requests.

**Deadlock:** Need = Maximum - Allocation. Banker's safety check repeatedly finds a process whose remaining need can be met by Work, then releases its allocated resources into Work. If every process can finish, the state is safe.

**Disk:** FCFS follows arrival order; SSTF selects the nearest pending track; SCAN sweeps toward a disk boundary; C-SCAN sweeps in one direction and returns to the opposite end.

### 5. Execution Instructions
1. Install Python 3.9+.
2. Extract the project ZIP.
3. Open a terminal in the extracted folder.
4. Run `python main.py`.
5. Select individual modules or option 5 to run all modules.
6. Run tests with `python -m unittest discover -s tests -v`.

### 6. Testing
The automated suite checks FCFS metrics, Round Robin completion, Best Fit allocation, invalid memory input, a known safe Banker state, and FCFS disk movement. It can be extended with boundary and malformed-input tests.

### 7. Limitations
- CPU SJF and Priority are non-preemptive.
- Memory management models contiguous variable-sized free blocks, not paging or virtual memory.
- Disk scheduling is a simplified track-level model; SCAN/C-SCAN movement includes boundary travel where applicable.
- The simulator is educational and does not control real OS resources.

### 8. Conclusion
The project integrates four core OS topics into one reusable application. Its modular structure, shared JSON input, common menu, logs, CSV output, and automated tests make it suitable for demonstration and further extension.
