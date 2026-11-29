"""
CPU Load Balancing Module

Simulates distribution of processes across multiple CPU cores
and calculates CPU load imbalance.
"""


def calculate_load(processes, cpu_count):
    """
    Distribute processes among CPU cores using greedy load balancing.

    Each process is assigned to the CPU currently having
    the lowest total workload.
    """

    if cpu_count <= 0:
        raise ValueError("CPU count must be greater than zero.")

    if not processes:
        raise ValueError("Process list cannot be empty.")

    # Create CPU cores
    cpus = []

    for i in range(cpu_count):
        cpus.append({
            "cpu": i + 1,
            "processes": [],
            "load": 0
        })

    # Sort processes by burst time, largest first.
    # This produces better load distribution.
    sorted_processes = sorted(
        processes,
        key=lambda p: p["burst"],
        reverse=True
    )

    # Assign each process to the least-loaded CPU.
    for process in sorted_processes:

        target_cpu = min(
            cpus,
            key=lambda cpu: cpu["load"]
        )

        target_cpu["processes"].append(process)
        target_cpu["load"] += process["burst"]

    loads = [cpu["load"] for cpu in cpus]

    total_load = sum(loads)
    average_load = total_load / cpu_count
    maximum_load = max(loads)
    minimum_load = min(loads)

    imbalance = maximum_load - minimum_load

    if average_load > 0:
        imbalance_percentage = (
            imbalance / average_load
        ) * 100
    else:
        imbalance_percentage = 0

    return {
        "cpu_count": cpu_count,
        "cpus": cpus,
        "total_load": total_load,
        "average_load": average_load,
        "maximum_load": maximum_load,
        "minimum_load": minimum_load,
        "imbalance": imbalance,
        "imbalance_percentage": imbalance_percentage
    }


def print_load_balance(result):
    """Display CPU load-balancing results."""

    print("\n" + "=" * 60)
    print("CPU LOAD BALANCING ANALYSIS")
    print("=" * 60)

    print(f"\nNumber of CPU Cores: {result['cpu_count']}")

    print("\nCPU Distribution:")
    print("-" * 60)

    for cpu in result["cpus"]:

        process_names = ", ".join(
            p["pid"] for p in cpu["processes"]
        )

        if not process_names:
            process_names = "No processes"

        print(
            f"CPU {cpu['cpu']}: "
            f"Load = {cpu['load']:<4} | "
            f"Processes = {process_names}"
        )

    print("-" * 60)

    print(f"Total CPU Load       : {result['total_load']}")
    print(f"Average CPU Load     : {result['average_load']:.2f}")
    print(f"Maximum CPU Load     : {result['maximum_load']}")
    print(f"Minimum CPU Load     : {result['minimum_load']}")
    print(f"Load Imbalance       : {result['imbalance']}")
    print(
        f"Imbalance Percentage : "
        f"{result['imbalance_percentage']:.2f}%"
    )

    if result["imbalance_percentage"] <= 10:
        status = "Excellent load distribution"
    elif result["imbalance_percentage"] <= 25:
        status = "Acceptable load distribution"
    else:
        status = "High load imbalance"

    print(f"Balance Status       : {status}")


def get_sample_processes():
    """Return sample processes for testing."""

    return [
        {"pid": "P1", "burst": 8},
        {"pid": "P2", "burst": 7},
        {"pid": "P3", "burst": 6},
        {"pid": "P4", "burst": 5},
        {"pid": "P5", "burst": 4},
        {"pid": "P6", "burst": 3},
        {"pid": "P7", "burst": 2},
        {"pid": "P8", "burst": 1}
    ]


if __name__ == "__main__":

    processes = get_sample_processes()

    print("\nOS LOAD BALANCER & RESOURCE ANALYZER")
    print("CPU Load Balancing Test")

    print("\nInput Processes:")

    for process in processes:
        print(
            f"{process['pid']} "
            f"| Burst Time: {process['burst']}"
        )

    result = calculate_load(
        processes,
        cpu_count=4
    )

    print_load_balance(result)
