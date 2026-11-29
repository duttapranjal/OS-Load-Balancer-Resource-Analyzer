def fcfs_disk(requests, head):
    """
    FCFS Disk Scheduling Algorithm.
    """

    current = head
    total_movement = 0
    sequence = [head]

    for request in requests:

        movement = abs(request - current)

        total_movement += movement
        current = request

        sequence.append(request)

    return {
        "sequence": sequence,
        "total_movement": total_movement,
        "average_movement": total_movement / len(requests)
    }


def sstf_disk(requests, head):
    """
    SSTF Disk Scheduling Algorithm.
    """

    remaining = requests.copy()

    current = head
    total_movement = 0
    sequence = [head]

    while remaining:

        closest = min(
            remaining,
            key=lambda request: abs(request - current)
        )

        movement = abs(
            closest - current
        )

        total_movement += movement
        current = closest

        sequence.append(closest)

        remaining.remove(closest)

    return {
        "sequence": sequence,
        "total_movement": total_movement,
        "average_movement": total_movement / len(requests)
    }


def print_disk_result(result, algorithm):

    print("\n" + "=" * 60)
    print(f"DISK SCHEDULING - {algorithm}")
    print("=" * 60)

    print("\nSeek Sequence:")

    print(
        " -> ".join(
            str(value)
            for value in result["sequence"]
        )
    )

    print(
        f"\nTotal Head Movement : "
        f"{result['total_movement']} cylinders"
    )

    print(
        f"Average Movement    : "
        f"{result['average_movement']:.2f} cylinders"
    )


def get_sample_data():

    requests = [
        98,
        183,
        37,
        122,
        14,
        124,
        65,
        67
    ]

    head = 53

    return requests, head
