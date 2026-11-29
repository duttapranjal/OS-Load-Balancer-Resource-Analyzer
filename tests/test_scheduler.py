import unittest

from modules.scheduler import (
    get_sample_processes,
    fcfs,
    sjf,
    round_robin
)


class TestScheduler(unittest.TestCase):

    def setUp(self):

        self.processes = get_sample_processes()

    def test_fcfs(self):

        result = fcfs(self.processes)

        self.assertEqual(
            result["algorithm"],
            "FCFS"
        )

        self.assertGreaterEqual(
            result["metrics"]["average_waiting_time"],
            0
        )

    def test_sjf(self):

        result = sjf(self.processes)

        self.assertEqual(
            result["algorithm"],
            "SJF"
        )

        self.assertGreaterEqual(
            result["metrics"]["average_waiting_time"],
            0
        )

    def test_round_robin(self):

        result = round_robin(
            self.processes,
            quantum=3
        )

        self.assertEqual(
            result["algorithm"],
            "Round Robin"
        )

        self.assertGreaterEqual(
            result["metrics"]["average_waiting_time"],
            0
        )


if __name__ == "__main__":

    unittest.main()
