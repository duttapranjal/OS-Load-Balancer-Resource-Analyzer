import unittest

from modules.disk import (
    get_sample_data,
    fcfs_disk,
    sstf_disk
)


class TestDisk(unittest.TestCase):

    def setUp(self):

        self.requests, self.head = (
            get_sample_data()
        )

    def test_fcfs(self):

        result = fcfs_disk(
            self.requests,
            self.head
        )

        self.assertEqual(
            result["total_movement"],
            640
        )

        self.assertEqual(
            result["average_movement"],
            80.0
        )

    def test_sstf(self):

        result = sstf_disk(
            self.requests,
            self.head
        )

        self.assertEqual(
            result["total_movement"],
            236
        )

        self.assertAlmostEqual(
            result["average_movement"],
            29.5
        )


if __name__ == "__main__":

    unittest.main()
