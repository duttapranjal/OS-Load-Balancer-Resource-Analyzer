#!/usr/bin/env python3
import json
import csv
import os
import subprocess
from modules.logger import log_event, log_result
from modules.charts import create_all_charts
from modules.scheduler import (
    get_sample_processes,
    fcfs,
    sjf,
    round_robin,
    print_result
)
from modules.load_balancer import (
    get_sample_processes as get_load_processes,
    calculate_load,
    print_load_balance
)
from modules.memory import (
    get_sample_processes as get_memory_processes,
    get_sample_blocks,
    first_fit,
    best_fit,
    print_memory_result
)
from modules.deadlock import (
    get_sample_data,
    print_deadlock_result
)
from modules.disk import (
    get_sample_data as get_disk_data,
    fcfs_disk,
    sstf_disk,
    print_disk_result
)
from modules.analyzer import (
    analyze_system,
    print_system_analysis,
    compare_algorithms,
    find_best_algorithms,
    print_best_algorithms
)
def show_banner():
    print("=" * 60)
    print("      OS LOAD BALANCER & RESOURCE ANALYZER")
    print("=" * 60)
    print("Integrated Operating System Resource Management Simulator")
    print()


def show_menu():
    print("\nMAIN MENU")
    print("-" * 40)
    print("1. Process Scheduling")
    print("2. CPU Load Balancing")
    print("3. Memory Management")
    print("4. Deadlock Management")
    print("5. Disk Scheduling")
    print("6. Performance Analysis")
    print("7. System Information")
    print("8. Exit")
    print("-" * 40)


def process_scheduling():
    log_event("CPU scheduling module started")

    print("\n" + "=" * 60)
    print("PROCESS SCHEDULING")
    print("=" * 60)

    processes = get_sample_processes()

    print("\nInput Processes:")
    print("-" * 40)

    for process in processes:
        print(
            f"{process['pid']} | "
            f"Arrival Time: {process['arrival']} | "
            f"Burst Time: {process['burst']}"
        )

    print("\nSelect Scheduling Algorithm")
    print("-" * 40)
    print("1. FCFS")
    print("2. SJF")
    print("3. Round Robin")
    print("4. Run All")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":

        result = fcfs(processes)
        print_result(result)

        log_result(
            "CPU Scheduling",
            f"Average waiting time = {result['metrics']['average_waiting_time']:.2f}"
        )

    elif choice == "2":

        result = sjf(processes)
        print_result(result)

        log_result(
            "CPU Scheduling",
            f"Average waiting time = {result['metrics']['average_waiting_time']:.2f}"
        )

    elif choice == "3":

        while True:
            try:
                quantum = int(
                    input("Enter Time Quantum: ").strip()
                )

                if quantum <= 0:
                    print("Time quantum must be greater than zero.")
                    continue

                break

            except ValueError:
                print("Please enter a valid integer.")

        result = round_robin(processes, quantum)
        print_result(result)

        log_result(
            "CPU Scheduling",
            f"Average waiting time = {result['metrics']['average_waiting_time']:.2f}"
        )

    elif choice == "4":

        print("\nRunning all scheduling algorithms...")

        fcfs_result = fcfs(processes)
        sjf_result = sjf(processes)
        rr_result = round_robin(processes, quantum=3)

        print_result(fcfs_result)
        print_result(sjf_result)
        print_result(rr_result)

        print("\n" + "=" * 60)
        print("SCHEDULING COMPARISON")
        print("=" * 60)

        print(
            f"{'Algorithm':<15}"
            f"{'Avg Waiting':<18}"
            f"{'Avg Turnaround':<18}"
        )

        print("-" * 60)

        results = [
            fcfs_result,
            sjf_result,
            rr_result
        ]

        for result in results:
            print(
                f"{result['algorithm']:<15}"
                f"{result['metrics']['average_waiting_time']:<18.2f}"
                f"{result['metrics']['average_turnaround_time']:<18.2f}"
            )

        log_result(
            "CPU Scheduling",
            "All scheduling algorithms executed successfully"
        )

    else:
        print("\nInvalid choice.")


def cpu_load_balancing():
    print("\n" + "=" * 60)
    print("CPU LOAD BALANCING")
    print("=" * 60)

    processes = get_load_processes()

    print("\nInput Processes:")
    print("-" * 40)

    for process in processes:
        print(
            f"{process['pid']} | "
            f"Burst Time: {process['burst']}"
        )

    while True:
        try:
            cpu_count = int(
                input("\nEnter number of CPU cores: ").strip()
            )

            if cpu_count <= 0:
                print("CPU count must be greater than zero.")
                continue

            break

        except ValueError:
            print("Please enter a valid integer.")

    result = calculate_load(
        processes,
        cpu_count
    )

    print_load_balance(result)
def memory_management():
    print("\n" + "=" * 60)
    print("MEMORY MANAGEMENT")
    print("=" * 60)

    processes = get_memory_processes()
    blocks = get_sample_blocks()

    print("\nMemory Blocks:")
    print("-" * 40)
    print(blocks)

    print("\nProcesses:")
    print("-" * 40)

    for process in processes:
        print(
            f"{process['pid']} | "
            f"Memory Required: {process['size']}"
        )

    print("\nSelect Memory Allocation Algorithm")
    print("-" * 40)
    print("1. First Fit")
    print("2. Best Fit")
    print("3. Run Both")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":

        result = first_fit(
            processes,
            blocks
        )

        print_memory_result(
            result,
            "FIRST FIT"
        )

    elif choice == "2":

        result = best_fit(
            processes,
            blocks
        )

        print_memory_result(
            result,
            "BEST FIT"
        )

    elif choice == "3":

        first_result = first_fit(
            processes,
            blocks
        )

        best_result = best_fit(
            processes,
            blocks
        )

        print_memory_result(
            first_result,
            "FIRST FIT"
        )

        print_memory_result(
            best_result,
            "BEST FIT"
        )

        print("\n" + "=" * 60)
        print("MEMORY ALLOCATION COMPARISON")
        print("=" * 60)

        print(
            f"{'Algorithm':<15}"
            f"{'Allocated':<15}"
            f"{'Failed':<10}"
            f"{'Utilization':<15}"
        )

        print("-" * 60)

        print(
            f"{'First Fit':<15}"
            f"{first_result['allocated_processes']:<15}"
            f"{first_result['failed_processes']:<10}"
            f"{first_result['utilization']:.2f}%"
        )

        print(
            f"{'Best Fit':<15}"
            f"{best_result['allocated_processes']:<15}"
            f"{best_result['failed_processes']:<10}"
            f"{best_result['utilization']:.2f}%"
        )

    else:

        print("\nInvalid choice.")
def deadlock_management():

    print("\n" + "=" * 60)
    print("DEADLOCK MANAGEMENT")
    print("=" * 60)

    print("\nUsing Banker's Algorithm")
    print("-" * 40)

    allocation, maximum, available = get_sample_data()

    print_deadlock_result(
        allocation,
        maximum,
        available
    )
def disk_scheduling():

    print("\n" + "=" * 60)
    print("DISK SCHEDULING")
    print("=" * 60)

    requests, head = get_disk_data()

    print("\nInitial Head Position:", head)

    print("\nDisk Requests:")
    print("-" * 40)
    print(requests)

    print("\nSelect Disk Scheduling Algorithm")
    print("-" * 40)
    print("1. FCFS")
    print("2. SSTF")
    print("3. Run Both")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":

        result = fcfs_disk(
            requests,
            head
        )

        print_disk_result(
            result,
            "FCFS"
        )

    elif choice == "2":

        result = sstf_disk(
            requests,
            head
        )

        print_disk_result(
            result,
            "SSTF"
        )

    elif choice == "3":

        fcfs_result = fcfs_disk(
            requests,
            head
        )

        sstf_result = sstf_disk(
            requests,
            head
        )

        print_disk_result(
            fcfs_result,
            "FCFS"
        )

        print_disk_result(
            sstf_result,
            "SSTF"
        )

        print("\n" + "=" * 60)
        print("DISK SCHEDULING COMPARISON")
        print("=" * 60)

        print(
            f"{'Algorithm':<15}"
            f"{'Total Movement':<20}"
            f"{'Average Movement':<20}"
        )

        print("-" * 60)

        print(
            f"{'FCFS':<15}"
            f"{fcfs_result['total_movement']:<20}"
            f"{fcfs_result['average_movement']:<20.2f}"
        )

        print(
            f"{'SSTF':<15}"
            f"{sstf_result['total_movement']:<20}"
            f"{sstf_result['average_movement']:<20.2f}"
        )

    else:

        print("\nInvalid choice.")
def performance_analysis():

    print("\n" + "=" * 60)
    print("PERFORMANCE ANALYSIS")
    print("=" * 60)

    log_event(
        "Performance analysis module started"
    )

    # ==========================
    # CPU SCHEDULING
    # ==========================

    cpu_processes = get_sample_processes()

    fcfs_result = fcfs(
        cpu_processes
    )

    sjf_result = sjf(
        cpu_processes
    )

    rr_result = round_robin(
        cpu_processes,
        quantum=3
    )

    cpu_results = [
        fcfs_result,
        sjf_result,
        rr_result
    ]

    # ==========================
    # MEMORY MANAGEMENT
    # ==========================

    memory_processes = get_memory_processes()

    memory_blocks = get_sample_blocks()

    first_fit_result = first_fit(
        memory_processes,
        memory_blocks
    )

    best_fit_result = best_fit(
        memory_processes,
        memory_blocks
    )

    memory_results = [
        first_fit_result,
        best_fit_result
    ]

    # ==========================
    # DISK SCHEDULING
    # ==========================

    requests, head = get_disk_data()

    fcfs_disk_result = fcfs_disk(
        requests,
        head
    )

    sstf_disk_result = sstf_disk(
        requests,
        head
    )

    disk_results = [
        fcfs_disk_result,
        sstf_disk_result
    ]

    # ==========================
    # DISPLAY COMPARISON
    # ==========================

    compare_algorithms(
        cpu_results,
        memory_results,
        disk_results
    )
    best_algorithms = find_best_algorithms(
        cpu_results,
        memory_results,
        disk_results
    )

    print_best_algorithms(
        best_algorithms
    )
    charts = create_all_charts(
        cpu_results,
        memory_results,
        disk_results
    )

    print("\nCHARTS GENERATED")
    print("-" * 70)

    print(f"CPU Chart: {charts['cpu']}")
    print(f"Memory Chart: {charts['memory']}")
    print(f"Disk Chart: {charts['disk']}")
# ==========================
    # SAVE PERFORMANCE RESULTS
    # ==========================

    os.makedirs(
        "outputs/results",
        exist_ok=True
    )

    performance_data = {
        "cpu_scheduling": {
            "FCFS": {
                "average_waiting_time":
                    fcfs_result["metrics"]["average_waiting_time"],
                "average_turnaround_time":
                    fcfs_result["metrics"]["average_turnaround_time"]
            },
            "SJF": {
                "average_waiting_time":
                    sjf_result["metrics"]["average_waiting_time"],
                "average_turnaround_time":
                    sjf_result["metrics"]["average_turnaround_time"]
            },
            "Round Robin": {
                "average_waiting_time":
                    rr_result["metrics"]["average_waiting_time"],
                "average_turnaround_time":
                    rr_result["metrics"]["average_turnaround_time"]
            }
        },

        "memory_management": {
            "First Fit": {
                "utilization":
                    first_fit_result["utilization"],
                "failed_processes":
                    first_fit_result["failed_processes"]
            },
            "Best Fit": {
                "utilization":
                    best_fit_result["utilization"],
                "failed_processes":
                    best_fit_result["failed_processes"]
            }
        },

        "disk_scheduling": {
            "FCFS": {
                "total_movement":
                    fcfs_disk_result["total_movement"],
                "average_movement":
                    fcfs_disk_result["average_movement"]
            },
            "SSTF": {
                "total_movement":
                    sstf_disk_result["total_movement"],
                "average_movement":
                    sstf_disk_result["average_movement"]
            }
        },

        "recommended_algorithms":
            best_algorithms
    }

    # Save JSON
    json_path = (
        "outputs/results/performance_results.json"
    )

    with open(
        json_path,
        "w"
    ) as file:

        json.dump(
            performance_data,
            file,
            indent=4
        )

    # Save CSV
    csv_path = (
        "outputs/results/performance_results.csv"
    )

    with open(
        csv_path,
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Category",
            "Algorithm",
            "Metric",
            "Value"
        ])

        for algorithm, result in performance_data[
            "cpu_scheduling"
        ].items():

            writer.writerow([
                "CPU Scheduling",
                algorithm,
                "Average Waiting Time",
                result["average_waiting_time"]
            ])

            writer.writerow([
                "CPU Scheduling",
                algorithm,
                "Average Turnaround Time",
                result["average_turnaround_time"]
            ])

        for algorithm, result in performance_data[
            "memory_management"
        ].items():

            writer.writerow([
                "Memory Management",
                algorithm,
                "Utilization",
                result["utilization"]
            ])

            writer.writerow([
                "Memory Management",
                algorithm,
                "Failed Processes",
                result["failed_processes"]
            ])

        for algorithm, result in performance_data[
            "disk_scheduling"
        ].items():

            writer.writerow([
                "Disk Scheduling",
                algorithm,
                "Total Head Movement",
                result["total_movement"]
            ])

            writer.writerow([
                "Disk Scheduling",
                algorithm,
                "Average Head Movement",
                result["average_movement"]
            ])

    print("\nPERFORMANCE RESULTS SAVED")
    print("-" * 70)
    print(f"JSON: {json_path}")
    print(f"CSV : {csv_path}")
    log_event(
        "Performance charts generated successfully"
    )

    log_event(
        "Performance comparison completed successfully"
    )
def system_information():
    log_event("System information module started")
    print("\n" + "=" * 60)
    print("SYSTEM INFORMATION")
    print("=" * 60)

    try:

        result = subprocess.run(
            ["./system_info.sh"],
            capture_output=True,
            text=True,
            check=True
        )

        print(result.stdout)
        log_event("System information collected successfully")

    except subprocess.CalledProcessError as error:

        print("\nError running system information script.")
        print(error)

    except FileNotFoundError:

        print("\nError: system_info.sh was not found.")

def main():

    show_banner()

    while True:

        show_menu()

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            process_scheduling()

        elif choice == "2":

            cpu_load_balancing()

        elif choice == "3":

            memory_management()

        elif choice == "4":

            deadlock_management()

        elif choice == "5":

            disk_scheduling()

        elif choice == "6":

            performance_analysis()

        elif choice == "7":

            system_information()

        elif choice == "8":

            print("\nExiting OS Load Balancer & Resource Analyzer...")
            break

        else:

            print("\nInvalid choice.")


if __name__ == "__main__":

    main()
