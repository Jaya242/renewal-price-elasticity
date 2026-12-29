"""Comparing like with like: renewal rates reweighted to a common habit mix.

Users with a renewal habit renew far more often than first-timers, so two groups (or one group before and after
a change) can differ in renewal only because their habit mix differs. Every rate that goes into an estimate is
therefore read at the SAME habit mix (the reference mix): the rate within each habit box, averaged with the
reference mix's weights.
"""
from __future__ import annotations

import pandas as pd

HABIT_BOXES = ("0", "1", "2-3", "4+")


def habit_mix(frame: pd.DataFrame) -> pd.Series:
    """Share of the frame's expiries in each habit box (sums to 1)."""
    counts = frame["habit"].value_counts()
    return (counts / counts.sum()).reindex(HABIT_BOXES, fill_value=0.0)


def reweighted_rate(frame: pd.DataFrame, mix: pd.Series) -> float:
    """The frame's renewal rate at the given habit mix.

    A habit box the frame has no expiries in is left out and the remaining weights are scaled up to sum to 1.
    Returns NaN for an empty frame.
    """
    if frame.empty:
        return float("nan")
    by_box = frame.groupby("habit")["renewed"].mean()
    weights = mix[mix.index.isin(by_box.index)]
    if weights.sum() == 0:
        return float("nan")
    weights = weights / weights.sum()
    return float((by_box.reindex(weights.index) * weights).sum())
