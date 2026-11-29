"""
Process Scheduling Module
Algorithms:
    1. FCFS - First Come First Serve
    2. SJF - Shortest Job First
    3. Round Robin
"""


def calculate_metrics(processes, completion_time):
    """
    Calculate waiting time and turnaround time.

    processes:
        List of dictionaries containing:
        pid, arrival, burst

    completion_time:
        Dictionary mapping PID -> completion time
    """

    results = []

    for process in processes:
        pid = process["pid"]
        arrival = process["arrival"]
        burst = process["burst"]

        completion = completion_time[pid]
        turnaround = completion - arrival
        waiting = turnaround - burst

        results.append({
            "pid": pid,
            "arrival": arrival,
            "burst": burst,
            "completion": completion,
            "turnaround": turnaround,
            "waiting": waiting
        })

    total_waiting = sum(p["waiting"] for p in results)
    total_turnaround = sum(p["turnaround"] for p in results)

    count = len(results)

    return {
        "processes": results,
        "average_waiting_time": total_waiting / count,
        "average_turnaround_time": total_turnaround / count
    }


def fcfs(processes):
    """
    First Come First Serve scheduling.
    Non-preemptive algorithm.
    """

    processes = sorted(processes, key=lambda p: (p["arrival"], p["pid"]))

    current_time = 0
    completion_time = {}
    gantt = []

    for process in processes:
        pid = process["pid"]
        arrival = process["arrival"]
        burst = process["burst"]

        # CPU remains idle if process has not arrived.
        if current_time < arrival:
            gantt.append({
                "pid": "IDLE",
                "start": current_time,
                "end": arrival
            })
            current_time = arrival

        start = current_time
        current_time += burst

        completion_time[pid] = current_time

        gantt.append({
            "pid": pid,
            "start": start,
            "end": current_time
        })

    metrics = calculate_metrics(processes, completion_time)

    return {
        "algorithm": "FCFS",
        "gantt": gantt,
        "metrics": metrics,
        "completion_time": completion_time,
        "total_time": current_time
    }


def sjf(processes):
    """
    Shortest Job First scheduling.
    Non-preemptive algorithm.
    """

    remaining = processes.copy()

    current_time = 0
    completed = 0
    completion_time = {}
    gantt = []

    while completed < len(processes):

        available = [
            p for p in remaining
            if p["arrival"] <= current_time
        ]

        if not available:
            next_arrival = min(p["arrival"] for p in remaining)

            gantt.append({
                "pid": "IDLE",
                "start": current_time,
                "end": next_arrival
            })

            current_time = next_arrival
            continue

        # Select shortest burst time.
        process = min(
            available,
            key=lambda p: (p["burst"], p["arrival"], p["pid"])
        )

        remaining.remove(process)

        pid = process["pid"]
        burst = process["burst"]

        start = current_time
        current_time += burst

        completion_time[pid] = current_time

        gantt.append({
            "pid": pid,
            "start": start,
            "end": current_time
        })

        completed += 1

    metrics = calculate_metrics(processes, completion_time)

    return {
        "algorithm": "SJF",
        "gantt": gantt,
        "metrics": metrics,
        "completion_time": completion_time,
        "total_time": current_time
    }


def round_robin(processes, quantum):
    """
    Round Robin scheduling.

    quantum:
        Time quantum used by the CPU.
    """

    if quantum <= 0:
        raise ValueError("Time quantum must be greater than zero.")

    processes = sorted(
        processes,
        key=lambda p: (p["arrival"], p["pid"])
    )

    remaining_burst = {
        p["pid"]: p["burst"]
        for p in processes
    }

    completion_time = {}

    ready_queue = []

    current_time = 0
    process_index = 0

    gantt = []

    while len(completion_time) < len(processes):

        # Add newly arrived processes.
        while (
            process_index < len(processes)
            and processes[process_index]["arrival"] <= current_time
        ):
            ready_queue.append(processes[process_index])
            process_index += 1

        # CPU is idle if no process is ready.
        if not ready_queue:

            if process_index < len(processes):
                next_arrival = processes[process_index]["arrival"]

                gantt.append({
                    "pid": "IDLE",
                    "start": current_time,
                    "end": next_arrival
                })

                current_time = next_arrival
                continue

        process = ready_queue.pop(0)

        pid = process["pid"]

        start = current_time

        execution_time = min(
            quantum,
            remaining_burst[pid]
        )

        current_time += execution_time

        remaining_burst[pid] -= execution_time

        gantt.append({
            "pid": pid,
            "start": start,
            "end": current_time
        })

        # Add processes that arrived during execution.
        while (
            process_index < len(processes)
            and processes[process_index]["arrival"] <= current_time
        ):
            ready_queue.append(processes[process_index])
            process_index += 1

        # Process finished.
        if remaining_burst[pid] == 0:

            completion_time[pid] = current_time

        else:

            # Process goes back to the end of the queue.
            ready_queue.append(process)

    metrics = calculate_metrics(processes, completion_time)

    return {
        "algorithm": "Round Robin",
        "quantum": quantum,
        "gantt": gantt,
        "metrics": metrics,
        "completion_time": completion_time,
        "total_time": current_time
    }


def print_result(result):
    """
    Display scheduling results in a readable format.
    """

    print("\n" + "=" * 60)
    print(f"ALGORITHM: {result['algorithm']}")
    print("=" * 60)

    if "quantum" in result:
        print(f"Time Quantum: {result['quantum']}")

    print("\nGantt Chart:")
    print("-" * 60)

    for block in result["gantt"]:
        print(
            f"{block['start']:>3} -> {block['end']:<3} "
            f"Process: {block['pid']}"
        )

    print("\nProcess Metrics:")
    print("-" * 80)

    print(
        f"{'PID':<8}"
        f"{'Arrival':<10}"
        f"{'Burst':<8}"
        f"{'Completion':<13}"
        f"{'Turnaround':<13}"
        f"{'Waiting':<10}"
    )

    for process in result["metrics"]["processes"]:
        print(
            f"{process['pid']:<8}"
            f"{process['arrival']:<10}"
            f"{process['burst']:<8}"
            f"{process['completion']:<13}"
            f"{process['turnaround']:<13}"
            f"{process['waiting']:<10}"
        )

    print("-" * 80)

    print(
        f"Average Waiting Time    : "
        f"{result['metrics']['average_waiting_time']:.2f}"
    )

    print(
        f"Average Turnaround Time : "
        f"{result['metrics']['average_turnaround_time']:.2f}"
    )

    print(
        f"Total CPU Time          : "
        f"{result['total_time']}"
    )


def get_sample_processes():
    """
    Sample dataset for testing.
    """

    return [
        {"pid": "P1", "arrival": 0, "burst": 8},
        {"pid": "P2", "arrival": 1, "burst": 4},
        {"pid": "P3", "arrival": 2, "burst": 2},
        {"pid": "P4", "arrival": 3, "burst": 6}
    ]


if __name__ == "__main__":

    processes = get_sample_processes()

    print("\nOS LOAD BALANCER & RESOURCE ANALYZER")
    print("Process Scheduling Test")

    print("\nInput Processes:")
    for process in processes:
        print(process)

    fcfs_result = fcfs(processes)
    print_result(fcfs_result)

    sjf_result = sjf(processes)
    print_result(sjf_result)

    rr_result = round_robin(processes, quantum=3)
    print_result(rr_result)
