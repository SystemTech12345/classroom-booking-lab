import csv
import unittest
from pathlib import Path

from booking import Booking


class BookingTests(unittest.TestCase):
    def test_scenarios(self):
        with Path(__file__).with_name("cases.csv").open() as source:
            for row in csv.DictReader(source):
                with self.subTest(case=row["case"]):
                    def booking(side):
                        return Booking(row[f"room_{side}"], int(row[f"start_{side}"]),
                                       int(row[f"end_{side}"]))
                    a, b = booking("a"), booking("b")
                    expected = row["conflict"] == "true"
                    self.assertEqual(a.conflicts_with(b), expected)
                    self.assertEqual(b.conflicts_with(a), expected)

    def test_invalid_input(self):
        for args in [("A101", 600, 600), ("A101", 700, 600),
                     ("A101", -1, 600), ("A101", 600, 1441), (" ", 540, 630)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                Booking(*args)


if __name__ == "__main__":
    unittest.main()
