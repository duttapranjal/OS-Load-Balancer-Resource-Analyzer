import unittest

from modules.memory import (
    get_sample_processes,
    get_sample_blocks,
    first_fit,
    best_fit
)


class TestMemory(unittest.TestCase):

    def setUp(self):

        self.processes = get_sample_processes()
        self.blocks = get_sample_blocks()

    def test_first_fit(self):

        result = first_fit(
            self.processes,
            self.blocks
        )

        self.assertGreaterEqual(
            result["allocated_memory"],
            0
        )

        self.assertGreaterEqual(
            result["utilization"],
            0
        )

        self.assertLessEqual(
            result["utilization"],
            100
        )

    def test_best_fit(self):

        result = best_fit(
            self.processes,
            self.blocks
        )

        self.assertGreaterEqual(
            result["allocated_memory"],
            0
        )

        self.assertGreaterEqual(
            result["utilization"],
            0
        )

        self.assertLessEqual(
            result["utilization"],
            100
        )


if __name__ == "__main__":

    unittest.main()
