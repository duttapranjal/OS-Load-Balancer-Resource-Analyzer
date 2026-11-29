import unittest

from modules.deadlock import (
    get_sample_data,
    calculate_need,
    is_safe_state
)


class TestDeadlock(unittest.TestCase):

    def setUp(self):

        (
            allocation,
            maximum,
            available
        ) = get_sample_data()

        self.allocation = allocation
        self.maximum = maximum
        self.available = available

    def test_need_matrix(self):

        need = calculate_need(
            self.maximum,
            self.allocation
        )

        self.assertEqual(
            need[0],
            [7, 4, 3]
        )

        self.assertEqual(
            need[1],
            [1, 2, 2]
        )

    def test_safe_state(self):

        safe, sequence, work = is_safe_state(
            self.allocation,
            self.maximum,
            self.available
        )

        self.assertTrue(safe)

        self.assertEqual(
            len(sequence),
            len(self.allocation)
        )


if __name__ == "__main__":

    unittest.main()
