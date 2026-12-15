# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Shared model row contract independent from feature construction."""

from dataclasses import dataclass


@dataclass(slots=True)
class FeatureRow:
    symbol: str
    date: str
    values: list[float]
    target: float | None = None
    target_date: str = ""
