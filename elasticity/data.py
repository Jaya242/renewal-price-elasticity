"""Loading the two data files.

subscriptions.csv.gz: one row per subscription that expired.
    user_id, language (Telugu / Tamil), pack (Monthly / Quarterly / Yearly), purchase_date, expiry_date,
    habit (renewals in the 24 months before this expiry: "0", "1", "2-3", "4+"),
    renewed (1 if the user bought again within 30 days of expiry), renewal_date, renewal_pack, amount_paid.

price_list.csv: the list price of each (language, pack), with the date each price took effect.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_subscriptions(path: str | Path | None = None) -> pd.DataFrame:
    """The expiries, with dates parsed and habit kept as text."""
    path = Path(path) if path else DATA_DIR / "subscriptions.csv.gz"
    df = pd.read_csv(path, dtype={"habit": str})
    for col in ("purchase_date", "expiry_date", "renewal_date"):
        df[col] = pd.to_datetime(df[col])
    return df


def load_price_list(path: str | Path | None = None) -> pd.DataFrame:
    path = Path(path) if path else DATA_DIR / "price_list.csv"
    prices = pd.read_csv(path)
    prices["valid_from"] = pd.to_datetime(prices["valid_from"])
    return prices.sort_values(["language", "pack", "valid_from"]).reset_index(drop=True)
