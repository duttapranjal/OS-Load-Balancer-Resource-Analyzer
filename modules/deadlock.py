def calculate_need(maximum, allocation):
    """
    Calculate the Need matrix.

    Need = Maximum - Allocation
    """

    need = []

    for i in range(len(maximum)):

        row = []

        for j in range(len(maximum[i])):

            row.append(
                maximum[i][j] - allocation[i][j]
            )

        need.append(row)

    return need


def is_safe_state(allocation, maximum, available):
    """
    Banker's Safety Algorithm.

    Returns:
        safe: True/False
        safe_sequence: list of process IDs
        need: Need matrix
    """

    need = calculate_need(maximum, allocation)

    work = available.copy()

    finish = [False] * len(allocation)

    safe_sequence = []

    while len(safe_sequence) < len(allocation):

        found = False

        for i in range(len(allocation)):

            if not finish[i]:

                can_run = True

                for j in range(len(available)):

                    if need[i][j] > work[j]:
                        can_run = False
                        break

                if can_run:

                    for j in range(len(available)):

                        work[j] += allocation[i][j]

                    finish[i] = True

                    safe_sequence.append(
                        f"P{i + 1}"
                    )

                    found = True

        if not found:
            break

    safe = all(finish)

    return safe, safe_sequence, need


def print_matrix(matrix, title):
    """Print a resource matrix."""

    print("\n" + title)
    print("-" * 50)

    for i, row in enumerate(matrix):

        print(
            f"P{i + 1}: "
            + " ".join(f"{value:>5}" for value in row)
        )


def print_deadlock_result(
    allocation,
    maximum,
    available
):
    """
    Run Banker's Algorithm and display the results.
    """

    safe, sequence, need = is_safe_state(
        allocation,
        maximum,
        available
    )

    print("\n" + "=" * 60)
    print("DEADLOCK MANAGEMENT - BANKER'S ALGORITHM")
    print("=" * 60)

    print_matrix(
        allocation,
        "Allocation Matrix"
    )

    print_matrix(
        maximum,
        "Maximum Matrix"
    )

    print_matrix(
        need,
        "Need Matrix"
    )

    print(
        "\nAvailable Resources:"
    )

    print(
        " ".join(
            str(value)
            for value in available
        )
    )

    print("\nSafety Analysis")
    print("-" * 50)

    if safe:

        print("System Status : SAFE")

        print(
            "Safe Sequence : "
            + " -> ".join(sequence)
        )

    else:

        print("System Status : UNSAFE")

        print(
            "No safe sequence exists."
        )


def get_sample_data():
    """
    Return sample data for Banker's Algorithm.
    """

    allocation = [
        [0, 1, 0],
        [2, 0, 0],
        [3, 0, 2],
        [2, 1, 1],
        [0, 0, 2]
    ]

    maximum = [
        [7, 5, 3],
        [3, 2, 2],
        [9, 0, 2],
        [2, 2, 2],
        [4, 3, 3]
    ]

    available = [3, 3, 2]

    return allocation, maximum, available
