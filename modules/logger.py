import os
from datetime import datetime


LOG_DIR = "logs"


def initialize_logger():

    os.makedirs(LOG_DIR, exist_ok=True)


def log_event(message):

    initialize_logger()

    log_file = os.path.join(LOG_DIR, "system.log")

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with open(log_file, "a") as file:

        file.write(
            f"[{timestamp}] {message}\n"
        )


def log_result(module, result):

    initialize_logger()

    log_file = os.path.join(LOG_DIR, "system.log")

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with open(log_file, "a") as file:

        file.write(
            f"[{timestamp}] {module}: {result}\n"
        )
