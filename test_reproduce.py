import unittest
from decimal import Decimal

from reproduce import panels, rows, totals


class PublishedTables(unittest.TestCase):
    def test_printed_precision(self):
        data = list(panels())
        self.assertEqual([key for key, _, _ in data], ["validation", "test", "external"])
        self.assertEqual([d for _, d, _ in data], list(map(Decimal, ["6.86", "7.83", "3.28"])))
        self.assertEqual(data[2][2]["reported"], Decimal("3.27"))
        self.assertEqual(data[2][2]["common"], data[2][2]["reported"])
        self.assertLess(data[1][2]["common_lower95"], 0)
        self.assertGreater(data[1][2]["common_upper95"], 0)

    def test_wider_panel(self):
        n, al, hsa = totals(rows("totals.csv"))
        self.assertEqual((n, al, hsa), (53, 8120, 8393))
        self.assertEqual(hsa - al, 273)
        self.assertEqual(f"{(hsa-al)/n:.2f}", "5.15")

    def test_inconsistent_total(self):
        sample = rows("totals.csv")
        sample[0]["al"] = "0"
        with self.assertRaises(ValueError):
            totals(sample)

    def test_duplicate_row(self):
        sample = rows("totals.csv")
        sample[0] = sample[1]
        with self.assertRaises(ValueError):
            totals(sample)
