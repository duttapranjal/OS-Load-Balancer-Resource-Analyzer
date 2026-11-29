"""
Memory Management Module

Algorithms:
    1. First Fit
    2. Best Fit

The module simulates allocation of processes
into fixed-size memory blocks.
"""


def first_fit(processes, blocks):
    """
    First Fit memory allocation.

    Each process is assigned to the first available
    memory block large enough to contain it.
    """

    remaining_blocks = blocks.copy()
    allocation = []

    for process in processes:

        allocated = False

        for i in range(len(remaining_blocks)):

            if remaining_blocks[i] >= process["size"]:

                remaining_blocks[i] -= process["size"]

                allocation.append({
                    "pid": process["pid"],
                    "size": process["size"],
                    "block": i + 1,
                    "remaining": remaining_blocks[i],
                    "status": "Allocated"
                })

                allocated = True
                break

        if not allocated:

            allocation.append({
                "pid": process["pid"],
                "size": process["size"],
                "block": None,
                "remaining": None,
                "status": "Not Allocated"
            })

    return calculate_memory_metrics(
        processes,
        blocks,
        allocation
    )


def best_fit(processes, blocks):
    """
    Best Fit memory allocation.

    Each process is assigned to the smallest
    available block that can contain it.
    """

    remaining_blocks = blocks.copy()
    allocation = []

    for process in processes:

        suitable_blocks = [
            (i, size)
            for i, size in enumerate(remaining_blocks)
            if size >= process["size"]
        ]

        if suitable_blocks:

            block_index, _ = min(
                suitable_blocks,
                key=lambda x: x[1]
            )

            remaining_blocks[block_index] -= process["size"]

            allocation.append({
                "pid": process["pid"],
                "size": process["size"],
                "block": block_index + 1,
                "remaining": remaining_blocks[block_index],
                "status": "Allocated"
            })

        else:

            allocation.append({
                "pid": process["pid"],
                "size": process["size"],
                "block": None,
                "remaining": None,
                "status": "Not Allocated"
            })

    return calculate_memory_metrics(
        processes,
        blocks,
        allocation
    )


def calculate_memory_metrics(processes, original_blocks, allocation):
    """
    Calculate memory utilization and fragmentation metrics.
    """

    total_memory = sum(original_blocks)

    allocated_memory = sum(
        item["size"]
        for item in allocation
        if item["status"] == "Allocated"
    )

    unused_memory = total_memory - allocated_memory

    allocated_processes = sum(
        1
        for item in allocation
        if item["status"] == "Allocated"
    )

    failed_processes = len(processes) - allocated_processes

    if total_memory > 0:
        utilization = (
            allocated_memory / total_memory
        ) * 100
    else:
        utilization = 0

    return {
        "allocation": allocation,
        "total_memory": total_memory,
        "allocated_memory": allocated_memory,
        "unused_memory": unused_memory,
        "allocated_processes": allocated_processes,
        "failed_processes": failed_processes,
        "utilization": utilization
    }


def print_memory_result(result, algorithm):
    """Display memory allocation results."""

    print("\n" + "=" * 70)
    print(f"MEMORY MANAGEMENT - {algorithm}")
    print("=" * 70)

    print("\nMemory Allocation:")
    print("-" * 70)

    print(
        f"{'PID':<8}"
        f"{'Size':<10}"
        f"{'Block':<10}"
        f"{'Remaining':<12}"
        f"{'Status':<15}"
    )

    for item in result["allocation"]:

        block = (
            str(item["block"])
            if item["block"] is not None
            else "-"
        )

        remaining = (
            str(item["remaining"])
            if item["remaining"] is not None
            else "-"
        )

        print(
            f"{item['pid']:<8}"
            f"{item['size']:<10}"
            f"{block:<10}"
            f"{remaining:<12}"
            f"{item['status']:<15}"
        )

    print("-" * 70)

    print(f"Total Memory       : {result['total_memory']}")
    print(f"Allocated Memory   : {result['allocated_memory']}")
    print(f"Unused Memory      : {result['unused_memory']}")
    print(f"Allocated Processes: {result['allocated_processes']}")
    print(f"Failed Processes   : {result['failed_processes']}")
    print(
        f"Memory Utilization : "
        f"{result['utilization']:.2f}%"
    )


def get_sample_processes():
    """Sample processes requiring memory."""

    return [
        {"pid": "P1", "size": 212},
        {"pid": "P2", "size": 417},
        {"pid": "P3", "size": 112},
        {"pid": "P4", "size": 426},
    ]


def get_sample_blocks():
    """Sample memory blocks."""

    return [100, 500, 200, 300, 600]


if __name__ == "__main__":

    processes = get_sample_processes()
    blocks = get_sample_blocks()

    print("\nOS LOAD BALANCER & RESOURCE ANALYZER")
    print("Memory Management Test")

    print("\nProcesses:")

    for process in processes:
        print(
            f"{process['pid']} "
            f"| Memory Required: {process['size']}"
        )

    print("\nMemory Blocks:")
    print(blocks)

    first_fit_result = first_fit(
        processes,
        blocks
    )

    print_memory_result(
        first_fit_result,
        "FIRST FIT"
    )

    best_fit_result = best_fit(
        processes,
        blocks
    )

    print_memory_result(
        best_fit_result,
        "BEST FIT"
    )
