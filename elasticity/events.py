"""Price changes, read from the price list."""
from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

# How many months of expiries are read on each side of a price change. A Yearly pack has fewer
# expiries a month, so it gets a longer window.
WINDOW_MONTHS = {"Monthly": 4, "Quarterly": 4, "Yearly": 6}


@dataclass(frozen=True)
class PriceEvent:
    language: str
    pack: str
    change_date: pd.Timestamp
    price_before: float
    price_after: float

    @property
    def name(self) -> str:
        return f"{self.language} {self.pack} {self.price_before:g}->{self.price_after:g} ({self.change_date:%Y-%m-%d})"

    @property
    def window_months(self) -> int:
        return WINDOW_MONTHS[self.pack]


def price_events(prices: pd.DataFrame) -> list[PriceEvent]:
    """Every price change in the list: a row whose price differs from the row before it for the same product."""
    events = []
    for (language, pack), rows in prices.groupby(["language", "pack"], sort=True):
        rows = rows.sort_values("valid_from")
        previous = None
        for row in rows.itertuples(index=False):
            if previous is not None and row.price != previous.price:
                events.append(PriceEvent(language, pack, row.valid_from, float(previous.price), float(row.price)))
            previous = row
    return sorted(events, key=lambda e: e.change_date)
