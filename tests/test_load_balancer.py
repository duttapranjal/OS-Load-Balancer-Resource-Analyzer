import unittest

from modules.load_balancer import (
    get_sample_processes,
    calculate_load
)


class TestLoadBalancer(unittest.TestCase):

    def setUp(self):

        self.processes = get_sample_processes()

    def test_load_calculation(self):

        result = calculate_load(
            self.processes,
            4
        )

        self.assertEqual(
            result["cpu_count"],
            4
        )

        self.assertEqual(
            len(result["cpus"]),
            4
        )

        self.assertGreaterEqual(
            result["total_load"],
            0
        )

        self.assertGreaterEqual(
            result["average_load"],
            0
        )

        self.assertGreaterEqual(
            result["maximum_load"],
            result["minimum_load"]
        )

        self.assertGreaterEqual(
            result["imbalance_percentage"],
            0
        )


if __name__ == "__main__":

    unittest.main()
