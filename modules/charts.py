import os
import matplotlib.pyplot as plt


CHART_DIR = "outputs/charts"


def initialize_chart_directory():

    os.makedirs(
        CHART_DIR,
        exist_ok=True
    )


def create_cpu_chart(cpu_results):

    initialize_chart_directory()

    names = [
        "FCFS",
        "SJF",
        "Round Robin"
    ]

    waiting_times = [
        result["metrics"]["average_waiting_time"]
        for result in cpu_results
    ]

    plt.figure(figsize=(8, 5))

    plt.bar(
        names,
        waiting_times
    )

    plt.title(
        "CPU Scheduling - Average Waiting Time"
    )

    plt.xlabel("Algorithm")
    plt.ylabel("Average Waiting Time")

    plt.tight_layout()

    path = os.path.join(
        CHART_DIR,
        "cpu_scheduling_comparison.png"
    )

    plt.savefig(path)
    plt.close()

    return path


def create_memory_chart(memory_results):

    initialize_chart_directory()

    names = [
        "First Fit",
        "Best Fit"
    ]

    utilization = [
        result["utilization"]
        for result in memory_results
    ]

    plt.figure(figsize=(8, 5))

    plt.bar(
        names,
        utilization
    )

    plt.title(
        "Memory Management - Utilization"
    )

    plt.xlabel("Algorithm")
    plt.ylabel("Memory Utilization (%)")

    plt.tight_layout()

    path = os.path.join(
        CHART_DIR,
        "memory_utilization_comparison.png"
    )

    plt.savefig(path)
    plt.close()

    return path


def create_disk_chart(disk_results):

    initialize_chart_directory()

    names = [
        "FCFS",
        "SSTF"
    ]

    movements = [
        result["total_movement"]
        for result in disk_results
    ]

    plt.figure(figsize=(8, 5))

    plt.bar(
        names,
        movements
    )

    plt.title(
        "Disk Scheduling - Head Movement"
    )

    plt.xlabel("Algorithm")
    plt.ylabel("Total Head Movement")

    plt.tight_layout()

    path = os.path.join(
        CHART_DIR,
        "disk_scheduling_comparison.png"
    )

    plt.savefig(path)
    plt.close()

    return path


def create_all_charts(
    cpu_results,
    memory_results,
    disk_results
):

    cpu_chart = create_cpu_chart(
        cpu_results
    )

    memory_chart = create_memory_chart(
        memory_results
    )

    disk_chart = create_disk_chart(
        disk_results
    )

    return {
        "cpu": cpu_chart,
        "memory": memory_chart,
        "disk": disk_chart
    }
