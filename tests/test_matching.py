import math
import unittest

import pandas as pd

from elasticity.matching import habit_mix, reweighted_rate


def frame(rows):
    """rows: [(habit, renewed), ...]"""
    return pd.DataFrame(rows, columns=["habit", "renewed"])


class HabitMix(unittest.TestCase):
    def test_shares_sum_to_one_with_every_box(self):
        mix = habit_mix(frame([("0", 1), ("0", 0), ("4+", 1)]))
        self.assertAlmostEqual(mix.sum(), 1.0)
        self.assertEqual(list(mix.index), ["0", "1", "2-3", "4+"])
        self.assertAlmostEqual(mix["0"], 2 / 3)
        self.assertEqual(mix["1"], 0.0)


class ReweightedRate(unittest.TestCase):
    def test_own_mix_gives_the_plain_rate(self):
        f = frame([("0", 0), ("0", 0), ("0", 1), ("4+", 1)])
        self.assertAlmostEqual(reweighted_rate(f, habit_mix(f)), f["renewed"].mean())

    def test_other_mix_reweights_the_boxes(self):
        f = frame([("0", 0), ("0", 1), ("4+", 1), ("4+", 1)])      # box rates: 0 -> 0.5, 4+ -> 1.0
        mix = pd.Series({"0": 0.8, "1": 0.0, "2-3": 0.0, "4+": 0.2})
        self.assertAlmostEqual(reweighted_rate(f, mix), 0.8 * 0.5 + 0.2 * 1.0)

    def test_a_box_missing_from_the_frame_is_left_out(self):
        f = frame([("4+", 1), ("4+", 0)])
        mix = pd.Series({"0": 0.5, "1": 0.0, "2-3": 0.0, "4+": 0.5})
        self.assertAlmostEqual(reweighted_rate(f, mix), 0.5)

    def test_empty_frame_is_nan(self):
        self.assertTrue(math.isnan(reweighted_rate(frame([]), pd.Series({"0": 1.0}))))


if __name__ == "__main__":
    unittest.main()
