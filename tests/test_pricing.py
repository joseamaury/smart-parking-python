"""Unit tests for parking duration and pricing calculations."""

import unittest
from datetime import datetime, timedelta, timezone

from pricing import calculate_parking_fee


class TestPricing(unittest.TestCase):

    def setUp(self):
        """Set a fixed entry time for each test."""

        self.entry_time = datetime(
            2026, 12, 2, 10, 0, tzinfo=timezone.utc
        )

    def test_one_hour_parking(self):
        """Verify the parking fee for exactly one hour."""

        exit_time = self.entry_time + timedelta(hours=1)

        result = calculate_parking_fee(self.entry_time, exit_time)

        self.assertEqual(result["charged_hours"], 1)
        self.assertEqual(result["total_fee"], 4.00)

    def test_parking_fee_rounding(self):
        """Verify that partial hours are rounded up."""

        exit_time = self.entry_time + timedelta(hours=1, minutes=15)

        result = calculate_parking_fee(self.entry_time, exit_time)

        self.assertEqual(result["charged_hours"], 2)
        self.assertEqual(result["total_fee"], 8.00)

    def test_invalid_exit_time(self):
        """Verify that an exit before entry returns an error."""

        exit_time = self.entry_time - timedelta(hours=1)

        result = calculate_parking_fee(self.entry_time, exit_time)

        self.assertEqual(
            result,
            "Error: Exit time cannot be before entry time.",
        )


if __name__ == "__main__":
    unittest.main()