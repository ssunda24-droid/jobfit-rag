"""Score tests. No API key or network needed: python -m unittest test_scoring -v"""

import unittest

from src.analysis.scoring import calculate_score


class CalculateScoreTests(unittest.TestCase):
    def test_all_supported_is_100(self):
        self.assertEqual(calculate_score(["SUPPORTED"] * 3), 100)

    def test_all_partial_is_50(self):
        self.assertEqual(calculate_score(["PARTIAL"] * 3), 50)

    def test_all_missing_is_0(self):
        self.assertEqual(calculate_score(["MISSING"] * 3), 0)

    def test_mixed_statuses(self):
        statuses = ["SUPPORTED", "SUPPORTED", "PARTIAL", "MISSING"]
        self.assertEqual(calculate_score(statuses), 62.5)

    def test_score_is_not_rounded(self):
        statuses = ["SUPPORTED", "MISSING", "MISSING"]
        self.assertAlmostEqual(calculate_score(statuses), 100 / 3)

    def test_no_requirements_is_0(self):
        self.assertEqual(calculate_score([]), 0)


if __name__ == "__main__":
    unittest.main()
