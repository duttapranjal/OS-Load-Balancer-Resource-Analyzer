# OS Load Balancer & Resource Analyzer

An integrated **Python-and-Bash Operating System Resource Management Simulator** designed to demonstrate, execute, compare, and analyze fundamental OS resource-management algorithms through a single menu-driven terminal application.

The project combines **CPU scheduling, CPU load balancing, memory allocation, deadlock analysis, disk scheduling, performance analysis, Bash-based system information, automated testing, logging, chart generation, and JSON/CSV result export**.

---

## 📌 Features

### CPU Scheduling
Implements three classical CPU scheduling algorithms:

- **FCFS — First Come First Serve**
- **SJF — Shortest Job First**
- **Round Robin**

The scheduler calculates:

- Completion Time
- Turnaround Time
- Waiting Time
- Average Waiting Time
- Average Turnaround Time
- Gantt-style execution sequence

### CPU Load Balancing

Uses a greedy load-balancing approach to distribute processes among multiple CPU cores.

The module calculates:

- CPU-wise process distribution
- Total CPU load
- Average CPU load
- Maximum CPU load
- Minimum CPU load
- Load imbalance percentage

### Memory Management

Implements:

- **First Fit**
- **Best Fit**

The module reports:

- Memory block allocation
- Remaining memory
- Allocation status
- Total memory
- Allocated memory
- Unused memory
- Failed processes
- Memory utilization

### Deadlock Management

Implements **Banker's Algorithm** for deadlock safety analysis.

It calculates:

- Allocation Matrix
- Maximum/Claim Matrix
- Need Matrix
- Available Resources
- Safe State
- Safe Sequence

### Disk Scheduling

Implements:

- **FCFS — First Come First Serve**
- **SSTF — Shortest Seek Time First**

The module calculates:

- Seek sequence
- Total head movement
- Average head movement

### Performance Analysis

The analyzer compares algorithms using quantitative metrics:

| Resource | Primary Metric | Preferred Result |
|---|---|---|
| CPU Scheduling | Average Waiting Time | Lower |
| Memory Management | Memory Utilization | Higher |
| Disk Scheduling | Total Head Movement | Lower |

It also generates recommendations based on the calculated results.

### Bash System Information

`system_info.sh` collects Linux host/VM information including:

- Hostname
- Operating System
- Kernel Version
- CPU Cores
- CPU Model
- Memory Usage
- Disk Usage
- System Uptime
- Current Date and Time

Python invokes the Bash script using `subprocess`.

### Data Export

Performance results are exported as:

- JSON
- CSV

### Visualization

Performance comparison charts are generated using **Matplotlib**.

### Logging

Application activity is recorded in:

```text
logs/system.log
```

### Automated Testing

The project contains automated tests for:

- CPU Scheduling
- CPU Load Balancing
- Memory Management
- Deadlock Management
- Disk Scheduling

The final test suite contains **10 tests, with all 10 passing**.

---

## 🏗️ Project Architecture

```text
OS-Load-Balancer-Resource-Analyzer/
│
├── main.py
├── run.sh
├── system_info.sh
├── requirements.txt
├── README.md
│
├── modules/
│   ├── scheduler.py
│   ├── load_balancer.py
│   ├── memory.py
│   ├── deadlock.py
│   ├── disk.py
│   ├── analyzer.py
│   ├── charts.py
│   └── logger.py
│
├── tests/
│   ├── test_scheduler.py
│   ├── test_load_balancer.py
│   ├── test_memory.py
│   ├── test_deadlock.py
│   └── test_disk.py
│
├── logs/
│   └── system.log
│
└── outputs/
    ├── charts/
    └── results/
```

The project follows a modular architecture where `main.py` acts as the controller, individual modules implement algorithms, `analyzer.py` performs comparisons, `charts.py` creates visualizations, `logger.py` records activity, and `system_info.sh` provides Linux host information.

---

## 🔄 Application Workflow

```text
                ┌─────────────────────┐
                │       User          │
                │   Terminal Input    │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │       main.py       │
                │ Controller / Menu   │
                └──────────┬──────────┘
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
        ▼                  ▼                  ▼
   CPU Scheduling     Memory Management   Deadlock
   Load Balancing     Disk Scheduling     Analysis
        │                  │                  │
        └──────────────────┼──────────────────┘
                           ▼
                ┌─────────────────────┐
                │     analyzer.py     │
                │ Performance Analysis│
                └──────────┬──────────┘
                           │
              ┌────────────┼────────────┐
              ▼            ▼            ▼
           Charts       JSON/CSV       Logs
         Matplotlib      Export       system.log
```

---

## ⚙️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application and algorithms |
| Bash | Linux system information |
| Matplotlib | Performance visualization |
| unittest | Automated testing |
| JSON | Structured result export |
| CSV | Tabular result export |
| Linux | Execution environment |

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/duttapranjal/OS-Load-Balancer-Resource-Analyzer.git
```

Move into the project directory:

```bash
cd OS-Load-Balancer-Resource-Analyzer
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

### 3. Activate the Virtual Environment

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Application

The easiest way to start the project is:

```bash
./run.sh
```

Alternatively:

```bash
python3 main.py
```

After starting, the application displays the main menu.

Example:

```text
============================================================
      OS LOAD BALANCER & RESOURCE ANALYZER
============================================================

Integrated Operating System Resource Management Simulator

MAIN MENU
------------------------------------------------------------
1. Process Scheduling
2. CPU Load Balancing
3. Memory Management
4. Deadlock Management
5. Disk Scheduling
6. Performance Analysis
7. System Information
8. Exit
------------------------------------------------------------

Enter your choice:
```

---

## 🧪 Running Tests

Run the complete automated test suite using:

```bash
python -m unittest discover -v
```

Expected result:

```text
Ran 10 tests

OK
```

The tests cover the five core resource-management modules.

---

## 📊 Sample Results

The project was tested using controlled sample workloads.

### CPU Scheduling

| Algorithm | Avg. Waiting Time | Avg. Turnaround Time |
|---|---:|---:|
| FCFS | 7.00 | 12.00 |
| SJF | **6.50** | **11.50** |
| Round Robin | 8.75 | 13.75 |

**Best result:** SJF

SJF achieved the lowest average waiting time and turnaround time for the tested workload.

---

### Memory Management

| Algorithm | Utilization | Failed Processes |
|---|---:|---:|
| First Fit | 43.59% | 1 |
| Best Fit | **68.65%** | **0** |

**Best result:** Best Fit

Best Fit achieved higher memory utilization and successfully allocated all four sample processes.

---

### Disk Scheduling

| Algorithm | Total Head Movement | Average Movement |
|---|---:|---:|
| FCFS | 640 | 80.00 |
| SSTF | **236** | **29.50** |

**Best result:** SSTF

SSTF significantly reduced total disk-head movement for the selected request queue.

---

### CPU Load Balancing

For the sample workload:

```text
Number of CPUs: 4
Load per CPU:   9 units
Imbalance:      0%
```

The workload is evenly distributed across the four CPUs.

---

### Deadlock Management

The implemented sample state is reported as:

```text
SAFE

Safe Sequence:
P2 → P4 → P5 → P1 → P3
```

This is determined using the Need matrix and Banker's safety algorithm.

---

## 📈 Performance Analysis

For the current sample workload, the recommended algorithms are:

| Area | Recommended Algorithm | Reason |
|---|---|---|
| CPU | **SJF** | Lowest average waiting time: 6.50 |
| Memory | **Best Fit** | Highest utilization: 68.65% |
| Disk | **SSTF** | Lowest head movement: 236 |

The project also calculates a combined performance score. For the current sample values, the score is approximately **53.33/100**, classified as **MODERATE**.

> The overall score is a project-defined analytical indicator and is not an operating-system standard.

---

## 📁 Generated Outputs

After running performance analysis, the project generates:

```text
outputs/
├── charts/
│   ├── cpu_scheduling_comparison.png
│   ├── memory_utilization_comparison.png
│   └── disk_scheduling_comparison.png
│
└── results/
    ├── performance_results.json
    └── performance_results.csv
```

Application activity is recorded in:

```text
logs/system.log
```

These outputs provide structured performance data, charts, and timestamped application activity.

---

## 🖥️ Linux / Bash Integration

The project is designed to run in a Linux environment because the Bash integration uses Linux system commands.

Run:

```bash
./system_info.sh
```

The script collects information about the current Linux host/VM, including CPU, memory, disk, kernel, uptime and operating-system information.

The Python application automatically invokes this script when **System Information** is selected.

---

## 🎯 Educational Objectives

This project demonstrates practical implementation of important Operating System concepts:

- CPU Scheduling
- CPU Load Balancing
- Memory Allocation
- Deadlock Avoidance
- Banker's Algorithm
- Disk Scheduling
- Resource Utilization
- Performance Comparison
- Linux/Bash Integration
- Automated Testing
- Logging
- Data Visualization
- JSON/CSV Data Export

The project focuses on **educational simulation** and does not modify or control a real operating-system kernel or hardware resource manager.

---

## ⚠️ Limitations

- Algorithms operate as simulations rather than controlling a real OS.
- The current implementation uses small built-in sample datasets.
- CPU scheduling currently includes FCFS, SJF and Round Robin.
- Memory management currently focuses on First Fit and Best Fit.
- Bash system-information values depend on the Linux host/VM where the project is executed.

---

## 🔮 Future Enhancements

Possible future improvements include:

- SRTF
- Priority Scheduling
- Multilevel Feedback Queue
- Worst Fit
- Paging
- FIFO Page Replacement
- LRU Page Replacement
- Optimal Page Replacement
- SCAN
- C-SCAN
- LOOK
- C-LOOK
- Advanced deadlock detection
- Resource-request simulation
- Custom JSON datasets
- Interactive data entry
- Graphical dashboard
- Larger benchmark workloads
- Randomized datasets

These enhancements are identified as future extensions in the project report.

---

## 🧑‍💻 Project Author

**Pranjal Dutta**

B.Tech CSE Core — Section B  
3rd Year, 5th Semester  
K.R. Mangalam University  
Academic Year 2026–27

---

## 📚 Project Type

**Academic Capstone Project**

**Domain:** Operating Systems / Systems Programming

**Primary Language:** Python

**Supporting Language:** Bash

**Environment:** Linux / Linux Virtual Machine

---

## 📜 License

This project was developed for educational and academic purposes.

You may use the implementation for learning and reference purposes, with appropriate attribution to the original author.

---

## ⭐ Project Highlights

```text
✓ CPU Scheduling
✓ CPU Load Balancing
✓ Memory Management
✓ Banker's Algorithm
✓ Deadlock Safety Analysis
✓ Disk Scheduling
✓ Linux/Bash Integration
✓ Performance Analysis
✓ Matplotlib Charts
✓ JSON/CSV Export
✓ Activity Logging
✓ Automated Testing
✓ Modular Architecture
✓ 10/10 Automated Tests Passing
```

---

## 🏁 Quick Start

For a quick demonstration:

```bash
git clone https://github.com/duttapranjal/OS-Load-Balancer-Resource-Analyzer.git
cd OS-Load-Balancer-Resource-Analyzer

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt

./run.sh
```

Run tests:

```bash
python -m unittest discover -v
```

---

**OS Load Balancer & Resource Analyzer**  
*Integrated Operating System Resource Management Simulator*
